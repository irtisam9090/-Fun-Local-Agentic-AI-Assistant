# Error Analysis

The assignment needs at least 5 weak/failed responses from YOUR real run. I cannot know them before you run the agent with Gemma, so fill the table from `tests/test_cases.md` and the files in `outputs/`.

## Table (fill with real findings)

| Test Case | Problem Found | Possible Reason | Fix Applied |
|-----------|---------------|-----------------|-------------|
| (e.g. #6 Model failed in production, Instagram, Meme) | | | |
| | | | |
| | | | |
| | | | |
| | | | |

## Things small models commonly get wrong (check whether you saw them)

These are typical issues to look for, not observed results:
- Generic captions with no specific detail → improved by adding audience, tone and platform rules to prompts.
- Humor / meme tone not funny → add 1-2 example memes inside the prompt.
- Reel script too long → fixed 4 scenes and a 30-second limit are already in the prompt.
- Irrelevant or too many hashtags → the tool limits and de-duplicates them per platform.
- Invented metrics (e.g. "98% accuracy") → prompt forbids them; check outputs anyway.
- Output format not followed (missing `Title:` etc.) → tool falls back to the first line.

## Suggested improvements (at least 3 required)
1. Add few-shot examples to each prompt.
2. Add validation checks (length, hashtag count) with automatic retry.
3. Add a user feedback loop ("make it shorter / funnier").
4. Try a larger model for better quality.
5. Add a web search tool for real trending topics.
