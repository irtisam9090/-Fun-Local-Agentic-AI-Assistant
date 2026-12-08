"""Agent tools for TrendPilot.

Every tool prints '[Tool Called]: <name>' so the workflow is visible,
and records the call in TOOL_LOG (used by the tests and the report).
"""
import json
import os
import re
import requests

from app import prompts

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("TRENDPILOT_MODEL", "gemma3:4b")
MOCK = os.getenv("TRENDPILOT_MOCK", "0") == "1"  # offline dry-run, no Ollama needed

TOOL_LOG: list = []


# --------------------------------------------------------------------------- #
# LLM connection
# --------------------------------------------------------------------------- #
def ask_ollama(prompt: str, model: str = None, temperature: float = 0.7) -> str:
    """Send a prompt to the local Ollama server and return the text reply."""
    if MOCK:
        return _mock_llm(prompt)
    payload = {
        "model": model or MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature},
    }
    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=300)
        r.raise_for_status()
        return r.json()["response"].strip()
    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Cannot connect to Ollama. Start it with 'ollama serve' and make sure "
            f"the model is pulled: ollama pull {model or MODEL}"
        )


def _log(name: str) -> None:
    print(f"[Tool Called]: {name}")
    TOOL_LOG.append(name)


def _mock_llm(prompt: str) -> str:
    """Tiny canned responses so the full pipeline can be tested without Ollama."""
    p = prompt.lower()
    if "numbered plan" in p:
        return "1. Understand topic\n2. Generate angles\n3. Pick best angle\n4. Write caption\n5. Hashtags\n6. Reel script\n7. Review\n8. Save"
    if "5 different viral content angles" in p:
        return ("1. The lesson was in the data, not the model\n2. Build log\n3. Mistakes I made\n"
                "4. Before vs after\n5. Beginner roadmap\nBEST: 1 - most relatable lesson")
    if "opening hook" in p:
        return "I built this project and the biggest lesson was not the model, it was the data."
    if "polished" in p and "caption" in p:
        return "This week I built an end-to-end project covering data, training and evaluation. It taught me patience and good debugging habits. What was your biggest lesson?"
    if "hashtags for a" in p:
        return "#AI #MachineLearning #Python #DeepLearning #Portfolio"
    if "30-second vertical video script" in p:
        return ('Scene 1 (0-5s): Visual: raw images | Voiceover: "Can AI do this?"\n'
                'Scene 2 (5-15s): Visual: training | Voiceover: "I trained a model."\n'
                'Scene 3 (15-25s): Visual: results | Voiceover: "Data mattered most."\n'
                'Scene 4 (25-30s): Visual: logo | Voiceover: "Follow for more."')
    if "thumbnail text" in p:
        return "Title: I Built an AI Project From Scratch\nThumbnail Text: AI IN ACTION"
    if "strict content reviewer" in p:
        return "1. Hook strong? Yes\n2. Clear? Yes\n3. Too long? No\n4. Tone? Yes\n5. Hashtags relevant? Yes\n6. Ready? Yes\nSCORE: 8/10\nIMPROVE:\n- Add one metric\n- Add a CTA"
    if "improve the" in p:
        return "This week I built an end-to-end project covering data, training and evaluation. Debugging taught me patience. Which lesson hit you hardest? Comment below."
    return "mock response"


# --------------------------------------------------------------------------- #
# Tools
# --------------------------------------------------------------------------- #
def trend_idea_generator(topic: str, platform: str, tone: str, avoid=None):
    """Tool 1: returns (list_of_angles, best_angle_text)."""
    _log("Trend Idea Generator")
    prompt = prompts.TREND_IDEA_PROMPT.format(topic=topic, platform=platform, tone=tone)
    if avoid:
        prompt += "\nDo NOT repeat these angles used before: " + "; ".join(avoid)
    raw = ask_ollama(prompt)
    lines = [l.strip() for l in raw.splitlines() if l.strip()]
    angles = [re.sub(r"^\d+[\).\s-]+", "", l) for l in lines if re.match(r"^\d+[\).]", l)]
    best_idx = 0
    for l in lines:
        m = re.match(r"^BEST:\s*(\d+)", l, re.I)
        if m:
            best_idx = max(0, min(int(m.group(1)) - 1, len(angles) - 1))
    best = angles[best_idx] if angles else raw.splitlines()[0]
    return angles, best


def hook_writer(topic: str, platform: str, tone: str, angle: str) -> str:
    """Tool 2a: strong opening hook."""
    _log("Hook Writer")
    out = ask_ollama(prompts.HOOK_PROMPT.format(topic=topic, platform=platform, tone=tone, angle=angle))
    return out.strip().strip('"')


def caption_writer(topic: str, platform: str, tone: str, angle: str, hook: str) -> str:
    """Tool 3: platform-specific caption."""
    _log("Caption Writer")
    rules = prompts.PLATFORM_RULES.get(platform, "")
    return ask_ollama(prompts.CAPTION_PROMPT.format(
        topic=topic, platform=platform, tone=tone, angle=angle, hook=hook, rules=rules))


def hashtag_generator(topic: str, platform: str) -> list:
    """Tool 4: returns a clean list of hashtags."""
    _log("Hashtag Generator")
    rules = prompts.PLATFORM_RULES.get(platform, "")
    raw = ask_ollama(prompts.HASHTAG_PROMPT.format(topic=topic, platform=platform, rules=rules), temperature=0.4)
    tags = re.findall(r"#\w+", raw)
    seen, clean = set(), []
    for t in tags:  # remove duplicates, keep order
        if t.lower() not in seen:
            seen.add(t.lower())
            clean.append(t)
    max_tags = {"LinkedIn": 5, "Instagram": 8, "TikTok": 5, "YouTube Shorts": 4, "X/Twitter": 3, "Facebook": 3}
    return clean[: max_tags.get(platform, 5)]


def reel_script_generator(topic: str, platform: str, tone: str, angle: str) -> str:
    """Tool 5: 30-second reel script."""
    _log("Reel Script Generator")
    return ask_ollama(prompts.REEL_PROMPT.format(topic=topic, platform=platform, tone=tone, angle=angle))


def title_thumbnail_generator(topic: str, platform: str, tone: str):
    """Tool 6: returns (title, thumbnail_text)."""
    _log("Title & Thumbnail Generator")
    raw = ask_ollama(prompts.TITLE_PROMPT.format(topic=topic, platform=platform, tone=tone))
    title = re.search(r"Title:\s*(.+)", raw, re.I)
    thumb = re.search(r"Thumbnail Text:\s*(.+)", raw, re.I)
    return (title.group(1).strip() if title else raw.splitlines()[0],
            thumb.group(1).strip() if thumb else "")


def content_reviewer(platform: str, tone: str, hook: str, caption: str, hashtags: list) -> str:
    """Tool 7: reviews the content and suggests improvements."""
    _log("Content Reviewer")
    return ask_ollama(prompts.REVIEW_PROMPT.format(
        platform=platform, tone=tone, hook=hook, caption=caption, hashtags=" ".join(hashtags)),
        temperature=0.3)


def caption_improver(platform: str, tone: str, caption: str, review: str) -> str:
    """Self-improvement step: rewrite the caption using reviewer feedback."""
    _log("Caption Improver")
    rules = prompts.PLATFORM_RULES.get(platform, "")
    return ask_ollama(prompts.IMPROVE_PROMPT.format(
        platform=platform, tone=tone, rules=rules, caption=caption, review=review))


def _slug(text: str, max_len: int = 40) -> str:
    s = re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")
    return s[:max_len].strip("_") or "output"


def file_saver(result: dict, fmt: str = "md") -> str:
    """Tool 8 (MANDATORY): saves the final result. Returns the relative file path.

    - post (.md)   -> outputs/generated_posts/
    - script (.md) -> outputs/generated_scripts/
    - full result (.json) -> outputs/saved_results/
    """
    _log("File Saver")
    slug = f"{_slug(result['topic'])}_{_slug(result['platform'])}"
    posts_dir = os.path.join(OUTPUT_DIR, "generated_posts")
    scripts_dir = os.path.join(OUTPUT_DIR, "generated_scripts")
    results_dir = os.path.join(OUTPUT_DIR, "saved_results")
    for d in (posts_dir, scripts_dir, results_dir):
        os.makedirs(d, exist_ok=True)

    post_path = os.path.join(posts_dir, f"{slug}_post.md")
    with open(post_path, "w", encoding="utf-8") as f:
        f.write(f"# {result.get('title', result['topic'])}\n\n")
        f.write(f"**Topic:** {result['topic']}  \n**Platform:** {result['platform']}  \n**Tone:** {result['tone']}\n\n")
        f.write(f"## Hook\n{result['hook']}\n\n## Caption\n{result['caption']}\n\n")
        f.write(f"## Hashtags\n{' '.join(result['hashtags'])}\n\n")
        f.write(f"## Thumbnail Text\n{result.get('thumbnail_text', '')}\n\n")
        f.write(f"## Review\n{result.get('review', '')}\n")

    if result.get("reel_script"):
        with open(os.path.join(scripts_dir, f"{slug}_script.md"), "w", encoding="utf-8") as f:
            f.write(f"# Reel Script - {result['topic']}\n\n{result['reel_script']}\n")

    with open(os.path.join(results_dir, f"{slug}.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)

    return os.path.relpath(post_path, BASE_DIR).replace("\\", "/")
