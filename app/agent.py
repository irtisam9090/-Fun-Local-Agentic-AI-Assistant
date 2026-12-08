"""TrendPilot agent: plan -> use tools -> review -> improve -> save -> answer."""
from app import tools, prompts
from app.memory import Memory

OUTPUT_TYPES = {
    "post": "Post only",
    "post+reel": "Post + Reel Script",
    "reel": "Reel Script only",
    "full": "Full content package",
}


class TrendPilotAgent:
    def __init__(self, memory: Memory = None, verbose: bool = True):
        self.memory = memory or Memory()
        self.verbose = verbose

    def _say(self, msg: str) -> None:
        if self.verbose:
            print(msg)

    # -- Step 2: planning ---------------------------------------------------
    def make_plan(self, topic, platform, tone, output_type) -> str:
        plan = tools.ask_ollama(prompts.PLANNER_PROMPT.format(
            topic=topic, platform=platform, tone=tone, output_type=output_type), temperature=0.3)
        return plan

    # -- Full workflow ------------------------------------------------------
    def run(self, topic: str, platform: str = "LinkedIn", tone: str = "Professional but exciting",
            output_type: str = "Post + Reel Script", improve: bool = True) -> dict:
        tools.TOOL_LOG.clear()
        ot = output_type.lower()
        reel_only = "only" in ot and ("reel" in ot or "script" in ot)
        want_post = not reel_only
        want_reel = any(k in ot for k in ("reel", "script", "full"))

        self._say(f"\n=== TrendPilot Agent ===\nMemory: {self.memory.summary()}")

        # Step 2: plan
        self._say("\n[Agent] Creating plan...")
        plan = self.make_plan(topic, platform, tone, output_type)
        self._say(plan)

        # Step 3: tools
        self._say("\n[Agent] Executing plan with tools...")
        avoid = self.memory.previous_angles(topic)
        angles, best = tools.trend_idea_generator(topic, platform, tone, avoid=avoid)
        hook = tools.hook_writer(topic, platform, tone, best)

        caption, hashtags, review = "", [], ""
        if want_post:
            caption = tools.caption_writer(topic, platform, tone, best, hook)
            hashtags = tools.hashtag_generator(topic, platform)

        reel_script = tools.reel_script_generator(topic, platform, tone, best) if want_reel else ""
        title, thumb = tools.title_thumbnail_generator(topic, platform, tone)

        # Review + self-improvement loop (agent checks its own output)
        if want_post:
            review = tools.content_reviewer(platform, tone, hook, caption, hashtags)
            if improve:
                caption = tools.caption_improver(platform, tone, caption, review)

        result = {
            "topic": topic,
            "platform": platform,
            "tone": tone,
            "output_type": output_type,
            "plan": plan,
            "content_ideas": angles,
            "content_idea": best,
            "hook": hook,
            "caption": caption,
            "hashtags": hashtags,
            "reel_script": reel_script,
            "title": title,
            "thumbnail_text": thumb,
            "review": review,
            "tools_used": list(tools.TOOL_LOG),
        }

        # Save + memory
        result["saved_file"] = tools.file_saver(result)
        self.memory.save_entry(topic, platform, tone, output_type, best, result["saved_file"])
        result["tools_used"] = list(tools.TOOL_LOG)
        return result


def format_result(r: dict) -> str:
    """Pretty final answer shown to the user."""
    lines = [
        f"Topic: {r['topic']}",
        f"Platform: {r['platform']}",
        f"Tone: {r['tone']}",
        "",
        f"Content Idea:\n{r['content_idea']}",
        "",
        f"Hook:\n{r['hook']}",
        "",
        f"{r['platform']} Caption:\n{r['caption']}" if r["caption"] else "",
        "",
        f"Hashtags:\n{' '.join(r['hashtags'])}" if r["hashtags"] else "",
        "",
        f"Reel Script:\n{r['reel_script']}" if r["reel_script"] else "",
        "",
        f"Title: {r['title']}",
        f"Thumbnail Text: {r['thumbnail_text']}",
        "",
        f"Review:\n{r['review']}" if r["review"] else "",
        "",
        f"Saved File:\n{r['saved_file']}",
    ]
    return "\n".join(l for l in lines if l is not None)
