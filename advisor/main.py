# advisor/main.py

import json
from pathlib import Path
from typing import Optional

# Make STORAGE_FILE module-relative to avoid CWD issues
STORAGE_FILE = Path(__file__).resolve().parent.parent / "fusion_agent" / "results_log.jsonl"


def _tail_lines(path: Path, n: int = 10) -> list[str]:
    """Read last n lines of a text file efficiently."""
    if not path.exists():
        return []
    # Simple implementation safe for moderately sized files
    with open(path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return [l.rstrip() for l in lines[-n:]]


def give_advice(tail: int = 10) -> Optional[dict]:
    """Read the latest record and print human-friendly advice.

    Returns the latest record dict or None if not available.
    """
    if not STORAGE_FILE.exists():
        print("No past results found at:", STORAGE_FILE)
        return None

    lines = _tail_lines(STORAGE_FILE, tail)
    if not lines:
        print("Results file is empty or unreadable:", STORAGE_FILE)
        return None

    # Parse last valid JSON line (in case last few lines have been truncated)
    latest = None
    for line in reversed(lines):
        try:
            latest = json.loads(line)
            break
        except json.JSONDecodeError:
            continue

    if latest is None:
        print("No valid JSON records found in the last", tail, "lines of", STORAGE_FILE)
        return None

    status = latest.get("fusion_result", {}).get("status", "Unknown")
    label = latest.get("text_agent_output", {}).get("label", "Unknown")
    risk = latest.get("fusion_result", {}).get("risk_score", None)

    # Nicely formatted output
    print("\n=== Latest Assessment ===")
    print(f"Timestamp: {latest.get('timestamp', 'unknown')}")
    print(f"Status: {status}  |  Risk score: {risk}")
    print(f"Detected emotion: {label}")

    # Rule-based feedback
    print("\n=== Advice ===")
    if status == "High Risk":
        print("⚠️  Severe distress detected. Contact a mental health professional or emergency services immediately.")
    elif status == "Moderate Risk":
        print("🧠  Elevated stress or depressive symptoms. Consider rest, sleep hygiene, and talking to someone you trust.")
    elif status == "Mild Risk":
        print("🙂  Mild signs of stress. Keep tracking habits, practice self-care, and consider light exercise or relaxation techniques.")
    else:
        print("✅  Appears stable. Maintain healthy routines and monitor changes.")

    return latest


if __name__ == "__main__":
    give_advice()
