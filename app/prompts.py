"""Prompt templates for every TrendPilot tool.

Each prompt is platform-aware and has explicit length / format limits.
Weak small-model outputs were fixed mainly by editing these prompts
(see report/error_analysis.md).
"""

PLATFORM_RULES = {
    "LinkedIn": "Professional tone, 120-200 words, short paragraphs, 1 line gaps, end with a question to invite comments. Max 5 hashtags.",
    "Instagram": "Casual and visual, 60-120 words, emojis allowed (max 4), strong first line. Max 8 hashtags.",
    "TikTok": "Very casual, fast pace, 30-60 words caption, trend-style hook. Max 5 hashtags.",
    "YouTube Shorts": "Curiosity-driven title, 40-80 words description. Max 4 hashtags.",
    "X/Twitter": "Max 270 characters total, punchy, no long paragraphs. Max 3 hashtags.",
    "Facebook": "Friendly, story style, 80-150 words. Max 3 hashtags.",
}

PLANNER_PROMPT = """You are the planner of an AI content agent.
Topic: {topic}
Platform: {platform}
Tone: {tone}
Output type: {output_type}

Write a short numbered plan (6-8 steps, one line each) the agent will follow to
create a viral content package. Output ONLY the numbered plan."""

TREND_IDEA_PROMPT = """You are a viral content strategist.
Topic: {topic}
Platform: {platform}
Tone: {tone}
Target audience: students, recruiters and AI/tech professionals.

Generate exactly 5 different viral content angles for this topic.
Format: a numbered list, one line per angle. Each angle must be specific, not generic.
Then add a last line that starts with 'BEST:' followed by the number of the best angle and
a one-sentence reason."""

HOOK_PROMPT = """Write ONE strong opening hook (max 25 words) for a {platform} post.
Topic: {topic}
Chosen angle: {angle}
Tone: {tone}
The hook must create curiosity or share a surprising lesson. Output ONLY the hook sentence."""

CAPTION_PROMPT = """Write a polished {platform} post caption.
Topic: {topic}
Chosen angle: {angle}
Hook (use it as the first line): {hook}
Tone: {tone}
Platform rules: {rules}

Rules:
- Mention what was built, what was learned, and one honest challenge.
- Do NOT invent numbers or metrics that the user did not give.
- Do NOT include hashtags in the caption (they are generated separately).
Output ONLY the caption text."""

HASHTAG_PROMPT = """Generate hashtags for a {platform} post about: {topic}
Rules: {rules}
Only hashtags that are directly relevant to the topic and platform.
Output ONLY the hashtags separated by spaces, each starting with #. No explanation."""

REEL_PROMPT = """Write a 30-second vertical video script about: {topic}
Platform: {platform}. Tone: {tone}. Chosen angle: {angle}

Use EXACTLY this format with 4 scenes (the whole script must be speakable in 30 seconds):
Scene 1 (0-5s): Visual: ... | Voiceover: "opening hook"
Scene 2 (5-15s): Visual: ... | Voiceover: "main explanation"
Scene 3 (15-25s): Visual: ... | Voiceover: "result or lesson"
Scene 4 (25-30s): Visual: ... | Voiceover: "closing line / call to action"
Output ONLY the script."""

TITLE_PROMPT = """Create a catchy title and thumbnail text for content about: {topic}
Platform: {platform}. Tone: {tone}.
Use EXACTLY this format:
Title: <max 10 words>
Thumbnail Text: <max 4 words, ALL CAPS>"""

REVIEW_PROMPT = """You are a strict content reviewer for {platform}.
Review the content below and answer each check with Yes or No and a short reason:
1. Is the hook strong?
2. Is the content clear?
3. Is the post too long for {platform}?
4. Is the tone suitable ({tone})?
5. Are the hashtags relevant?
6. Is it {platform}-ready?
End with a line 'SCORE: x/10' and a line 'IMPROVE:' with 2-3 concrete suggestions.

HOOK: {hook}
CAPTION: {caption}
HASHTAGS: {hashtags}"""

IMPROVE_PROMPT = """Improve the {platform} caption below using the reviewer's feedback.
Keep the same facts. Do NOT invent metrics. Keep the tone: {tone}.
Platform rules: {rules}

ORIGINAL CAPTION:
{caption}

REVIEWER FEEDBACK:
{review}

Output ONLY the improved caption text."""
