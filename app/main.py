"""CLI entry point: asks Topic / Platform / Tone / Output type, then runs the agent."""
from app.agent import TrendPilotAgent, format_result

PLATFORMS = ["LinkedIn", "Instagram", "TikTok", "YouTube Shorts", "X/Twitter", "Facebook"]
TONES = ["Professional but exciting", "Motivational", "Funny", "Short and catchy", "Meme style", "Inspirational"]
OUTPUT_TYPES = ["Post only", "Post + Reel Script", "Reel Script only"]


def choose(title: str, options: list) -> str:
    print(f"\n{title}")
    for i, o in enumerate(options, 1):
        print(f"  {i}. {o}")
    while True:
        val = input("Choose number (or type your own): ").strip()
        if val.isdigit() and 1 <= int(val) <= len(options):
            return options[int(val) - 1]
        if val:
            return val


def main() -> None:
    print("=" * 50)
    print(" TrendPilot - Local Agentic AI (Ollama)")
    print("=" * 50)
    agent = TrendPilotAgent()
    while True:
        topic = input("\nEnter your topic (or 'q' to quit): ").strip()
        if topic.lower() in ("q", "quit", "exit"):
            break
        if not topic:
            continue
        platform = choose("Choose platform:", PLATFORMS)
        tone = choose("Choose tone:", TONES)
        output_type = choose("Choose output type:", OUTPUT_TYPES)
        try:
            result = agent.run(topic, platform, tone, output_type)
        except RuntimeError as e:
            print(f"\n[Error] {e}")
            continue
        print("\n" + "=" * 50 + "\nFINAL OUTPUT\n" + "=" * 50)
        print(format_result(result))


if __name__ == "__main__":
    main()
