"""Runs the 10 required test cases and writes tests/test_cases.md.

Usage:
    python run_tests.py            # real run with Ollama (use this for your submission)
    TRENDPILOT_MOCK=1 python run_tests.py   # offline dry-run to check the pipeline only

After a real run, open tests/test_cases.md and fill the 'Useful?' column honestly.
"""
import os
import sys
from datetime import datetime

from app.agent import TrendPilotAgent
from app import tools

TEST_CASES = [
    ("YOLOv8 helmet detection", "LinkedIn", "Professional", "Post + Reel Script"),
    ("AI internship experience", "LinkedIn", "Motivational", "Post only"),
    ("Python learning journey", "Instagram", "Funny", "Reel Script only"),
    ("Machine learning project", "X/Twitter", "Short and catchy", "Post only"),
    ("Data annotation struggles", "LinkedIn", "Humorous", "Post only"),
    ("Model failed in production", "Instagram", "Meme style", "Reel Script only"),
    ("Final year project", "LinkedIn", "Professional", "Post + Reel Script"),
    ("Computer vision project", "YouTube Shorts", "Exciting", "Reel Script only"),
    ("Debugging FastAPI", "X/Twitter", "Funny", "Post only"),
    ("Open-source contribution", "LinkedIn", "Inspirational", "Post only"),
]


def main() -> None:
    agent = TrendPilotAgent(verbose=False)
    rows = []
    mode = "MOCK (dry run, not real model output)" if tools.MOCK else f"Ollama model: {tools.MODEL}"
    for i, (topic, platform, tone, otype) in enumerate(TEST_CASES, 1):
        print(f"[{i}/10] {topic} | {platform} | {tone}")
        try:
            r = agent.run(topic, platform, tone, otype)
            rows.append((i, topic, platform, tone, otype, ", ".join(r["tools_used"]), r["saved_file"], "PASS"))
        except Exception as e:  # keep going, record the failure
            rows.append((i, topic, platform, tone, otype, "-", "-", f"FAIL: {e}"))

    os.makedirs("tests", exist_ok=True)
    with open("tests/test_cases.md", "w", encoding="utf-8") as f:
        f.write("# Test Cases\n\n")
        f.write(f"Run date: {datetime.now():%Y-%m-%d %H:%M}  \nMode: {mode}\n\n")
        f.write("| # | Topic | Platform | Tone | Output type | Tools used | Saved file | Run status | Useful? (fill manually) |\n")
        f.write("|---|-------|----------|------|-------------|------------|------------|------------|-------------------------|\n")
        for row in rows:
            f.write("| " + " | ".join(str(c) for c in row) + " |  |\n")
    ok = sum(1 for r in rows if r[-1] == "PASS")
    print(f"\nDone: {ok}/10 runs completed. Results in tests/test_cases.md")
    sys.exit(0 if ok == 10 else 1)


if __name__ == "__main__":
    main()
