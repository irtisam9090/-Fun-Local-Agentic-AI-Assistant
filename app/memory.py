"""Simple JSON memory tool.

Stores the history of previous topics, platforms, tones and the generated
outputs so the agent can reuse them (for example, it avoids repeating the
same angle for the same topic).
"""
import json
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEMORY_FILE = os.path.join(BASE_DIR, "memory_data", "memory.json")


class Memory:
    def __init__(self, path: str = MEMORY_FILE):
        self.path = path
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        if not os.path.exists(self.path):
            self._write([])

    def _read(self) -> list:
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write(self, data: list) -> None:
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def save_entry(self, topic, platform, tone, output_type, angle, saved_file) -> None:
        data = self._read()
        data.append(
            {
                "time": datetime.now().isoformat(timespec="seconds"),
                "topic": topic,
                "platform": platform,
                "tone": tone,
                "output_type": output_type,
                "angle": angle,
                "saved_file": saved_file,
            }
        )
        self._write(data)

    def history(self, limit: int = 5) -> list:
        return self._read()[-limit:]

    def previous_angles(self, topic: str) -> list:
        """Angles already used for the same topic (to avoid repeating them)."""
        t = topic.strip().lower()
        return [e["angle"] for e in self._read() if e["topic"].strip().lower() == t and e.get("angle")]

    def last_entry(self):
        data = self._read()
        return data[-1] if data else None

    def summary(self) -> str:
        last = self.last_entry()
        if not last:
            return "No previous topics yet."
        return (
            f"Previous topic: {last['topic']} | Previous platform: {last['platform']} "
            f"| Previous style: {last['tone']}"
        )
