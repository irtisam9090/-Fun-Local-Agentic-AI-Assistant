# TrendPilot — Local Agentic AI Assistant Using Ollama

AIRI Team PITB — AI Internship Task 2.
TrendPilot takes a topic, platform, tone and output type, then **plans, calls tools, reviews its own output, improves it, saves it to a file and remembers it** — all with a local LLM (Gemma 3:4B via Ollama).

## Agent workflow

```
User input (topic, platform, tone, output type)
        ↓
Planner (LLM writes a numbered plan)
        ↓
Tools: Trend Idea Generator → Hook Writer → Caption Writer → Hashtag Generator
       → Reel Script Generator → Title & Thumbnail Generator
        ↓
Content Reviewer  →  Caption Improver (self-improvement loop)
        ↓
File Saver (.md + .json)  +  Memory (JSON)
        ↓
Final answer
```

Every tool prints `[Tool Called]: <name>` so the workflow is visible in the terminal.

## Tools (9)

| Tool | Purpose |
|------|---------|
| Trend Idea Generator | 5 viral angles, picks the best |
| Hook Writer | strong opening line |
| Caption Writer | platform-specific caption (rules per platform) |
| Hashtag Generator | clean, de-duplicated, platform-limited hashtags |
| Reel Script Generator | 30-second, 4-scene script |
| Title & Thumbnail Generator | title + thumbnail text |
| Content Reviewer | 6-point check + score + improvements |
| Caption Improver | rewrites caption using reviewer feedback |
| File Saver (mandatory) | saves `.md` post, `.md` script, `.json` full result |
| Memory (JSON) | stores previous topics/platform/tone; avoids repeating angles for same topic |

## Setup

```bash
# 1. Install Ollama from https://ollama.com and verify
ollama --version

# 2. Pull the model (or llama3.2:3b / phi3:mini / qwen2.5:3b)
ollama pull gemma3:4b
ollama run gemma3:4b      # test prompt: "Give me 5 viral LinkedIn post ideas about AI internships."

# 3. Python environment
python -m venv venv
venv\Scripts\activate          # Windows   (Linux/Mac: source venv/bin/activate)
pip install -r requirements.txt
```

To use another model: set an environment variable, e.g. `set TRENDPILOT_MODEL=llama3.2:3b` (Windows) or `export TRENDPILOT_MODEL=llama3.2:3b`.

## Run

```bash
python demo.py                    # CLI demo
streamlit run streamlit_app.py    # Streamlit demo
uvicorn api:app --reload          # FastAPI demo -> POST /generate-content (docs at /docs)
python run_tests.py               # runs the 10 test cases -> tests/test_cases.md
```

## Project structure

```
agentic_ai_task_2/
├── app/            main.py, agent.py, tools.py, memory.py, prompts.py
├── outputs/        generated_posts/, generated_scripts/, saved_results/
├── tests/          test_cases.md
├── screenshots/    ollama_running.png, demo_output.png, saved_file_output.png
├── report/         final_report.pdf (+ final_report.md, error_analysis.md, linkedin_post.md)
├── demo.py  streamlit_app.py  api.py  run_tests.py
├── README.md  requirements.txt
```

## Example

Input: *Topic: YOLOv8 helmet detection project • Platform: LinkedIn • Tone: Professional but exciting • Output: Post + Reel Script*
Output: content idea, hook, caption, hashtags, reel script, title, thumbnail text, review, saved file path (see `outputs/`).

## Limitations

- A 4B model can be generic or repeat itself; humor/meme tone is the weakest area.
- The model may invent details, so the prompts forbid made-up metrics. Always review before posting.
- Memory is a simple JSON file (no semantic search).
