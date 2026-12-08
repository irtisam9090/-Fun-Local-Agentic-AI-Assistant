# TrendPilot — A Local Agentic AI Assistant Using Ollama

**AIRI Team PITB — AI Internship Task 2** | Intern: Irtisam Bashir | Submitted to: Omar Farooq

## 1. Project Overview
I built TrendPilot, a local agentic AI assistant using Ollama and Gemma 3:4B. The agent takes a topic, platform, tone and output type from the user and produces a complete content package: content idea, hook, caption, hashtags, 30-second reel script, title, thumbnail text and review comments. It plans its steps, calls multiple tools, reviews and improves its own caption, saves the result to a file and stores the run in memory. The goal was to understand how agentic workflows differ from a simple chatbot.

## 2. Tools and Technologies Used
Python, Ollama, Gemma 3:4B, requests, Streamlit (UI), FastAPI (optional endpoint), JSON memory, Markdown/JSON file saving, GitHub.

## 3. Agent Workflow
User input → Planner creates a numbered plan → Trend Idea Generator picks the best angle → Hook Writer → Caption Writer → Hashtag Generator → Reel Script Generator → Title & Thumbnail Generator → Content Reviewer scores the output → Caption Improver rewrites using the feedback → File Saver stores the result → Memory stores topic/platform/tone → final output returned. Each tool call is printed as `[Tool Called]: <name>`.

## 4. Tools Implemented
- **Trend Idea Generator** — creates 5 specific angles and selects the best; avoids angles already used for the same topic (from memory).
- **Hook Writer** — one strong opening line (max 25 words).
- **Caption Writer** — platform-specific caption using per-platform rules (length, tone, hashtag limit); forbids invented metrics.
- **Hashtag Generator** — extracts, de-duplicates and limits hashtags per platform.
- **Reel Script Generator** — 4-scene, 30-second script with visuals and voiceover.
- **Title & Thumbnail Generator** — title (max 10 words) and thumbnail text (max 4 words).
- **Content Reviewer** — 6-point check (hook, clarity, length, tone, hashtags, platform-ready) + score + improvements.
- **Caption Improver** — self-improvement step using the reviewer's feedback.
- **File Saver** — saves `.md` post, `.md` script and `.json` full result.
- **Memory Tool** — JSON file with previous topics, platforms, tones and saved paths.

## 5. Demo and Outputs
Demo: CLI (`python demo.py`) and Streamlit (`streamlit run streamlit_app.py`); FastAPI endpoint `POST /generate-content` is also included.
Screenshots: `screenshots/ollama_running.png`, `screenshots/demo_output.png`, `screenshots/saved_file_output.png`.
Saved outputs: `outputs/generated_posts/`, `outputs/generated_scripts/`, `outputs/saved_results/`.

> **[FILL AFTER YOUR REAL RUN]** paste one example input and the real output here.

## 6. Testing
I tested the agent on 10 inputs (see `tests/test_cases.md`) covering LinkedIn, Instagram, X/Twitter and YouTube Shorts with professional, motivational, funny and meme tones.

> **[FILL AFTER YOUR REAL RUN]** write which outputs were strong and which were weak, based on what you actually saw.

## 7. Error Analysis
See `report/error_analysis.md`.

> **[FILL AFTER YOUR REAL RUN]** summarize 5 real weak outputs, why they happened and how you fixed them.

## 8. What I Learned
- How to run local LLMs using Ollama.
- The difference between a chatbot and an AI agent.
- How to connect tools to an LLM and log tool calls.
- Prompt design for structured outputs with length limits.
- How to save agent results and keep simple JSON memory.
- How a review-and-improve loop works.
- How to test and improve an agentic workflow.

## 9. Future Improvements
Web search tool, multi-agent workflow (planner / writer / reviewer), SQLite memory, PDF export, user feedback loop, image-prompt generator, a larger local model.
