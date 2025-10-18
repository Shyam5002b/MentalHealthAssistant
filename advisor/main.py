# advisor/main.py

import json
import argparse
from pathlib import Path
from typing import Optional
from collections import deque

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
except ImportError:
    # Fallback if 'rich' isn't installed
    Console = None

# -----------------------------
# Configuration
# -----------------------------
DEFAULT_LOG_PATH = Path(__file__).resolve().parent.parent / "fusion_agent" / "results_log.jsonl"

ADVICE_RULES = {
    "High Risk": "⚠️  Severe distress detected. Contact a mental health professional or emergency services immediately.",
    "Moderate Risk": "🧠  Elevated stress or depressive symptoms. Consider rest, sleep hygiene, and talking to someone you trust.",
    "Mild Risk": "🙂  Mild signs of stress. Keep tracking habits, practice self-care, and consider light exercise or relaxation techniques.",
    "default": "✅  Appears stable. Maintain healthy routines and monitor changes."
}


# -----------------------------
# Utility Functions
# -----------------------------
def _tail_lines(path: Path, n: int = 10) -> list[str]:
    """Read the last n lines efficiently (safe for large files)."""
    if not path.exists():
        return []
    with open(path, "r", encoding="utf-8") as f:
        return [l.rstrip() for l in deque(f, maxlen=n)]


def extract_latest_valid(lines: list[str]) -> Optional[dict]:
    """Find and parse the most recent valid JSON record."""
    for line in reversed(lines):
        try:
            return json.loads(line)
        except json.JSONDecodeError:
            continue
    return None


def get_advice(status: str) -> str:
    """Return textual advice based on risk status."""
    return ADVICE_RULES.get(status, ADVICE_RULES["default"])


# -----------------------------
# Display Functions
# -----------------------------
def pretty_print(latest: dict) -> None:
    """Nicely formatted console output using rich, if available."""
    timestamp = latest.get("timestamp", "unknown")
    fusion = latest.get("fusion_result", {})
    text_out = latest.get("text_agent_output", {})
    wearable_out = latest.get("wearable_agent_output", {})

    status = fusion.get("status", "Unknown")
    risk = fusion.get("risk_score", "N/A")
    label = text_out.get("label", "Unknown")
    text_score = text_out.get("score", "N/A")
    wearable_category = wearable_out.get("predicted_category", "Unknown")

    if Console:
        console = Console()
        
        # Main assessment table - single row format
        table = Table(title="Latest Assessment", show_header=True, header_style="bold magenta")
        table.add_column("Timestamp", style="cyan", width=21)
        table.add_column("Status", style="bold yellow", width=15)
        table.add_column("Risk Score", justify="right", style="bold red", width=10)
        table.add_column("Detected Emotion", style="green", width=16)

        table.add_row(str(timestamp), status, str(risk), label)
        
        console.print()
        console.print(table)
        console.print()

        # Advice panel with color coding
        advice_text = get_advice(status)
        
        # Choose border color based on risk level
        if "High Risk" in status:
            border_color = "red"
        elif "Moderate Risk" in status:
            border_color = "yellow"
        elif "Mild Risk" in status:
            border_color = "blue"
        else:
            border_color = "green"

        console.print(Panel(
            advice_text, 
            title="Advice", 
            border_style=border_color, 
            expand=False,
            padding=(0, 1)
        ))
        console.print()
    else:
        # Fallback for environments without rich
        print("\n=== Latest Assessment ===")
        print(f"Timestamp: {timestamp}")
        print(f"Status: {status}  |  Risk score: {risk}")
        print(f"Detected emotion: {label}")
        print(f"Wearable category: {wearable_category}")
        print("\n=== Advice ===")
        print(get_advice(status))


# -----------------------------
# Core Logic
# -----------------------------
def give_advice(log_path: Path = DEFAULT_LOG_PATH, tail: int = 10) -> Optional[dict]:
    """
    Read the latest fusion result from a JSONL file and print advice.
    
    Args:
        log_path (Path): Path to the log file.
        tail (int): Number of lines to read from the end of the log.

    Returns:
        dict | None: Latest valid record or None if not found.
    """
    if not log_path.exists():
        print(f"No past results found at: {log_path}")
        return None

    lines = _tail_lines(log_path, tail)
    if not lines:
        print(f"Results file is empty or unreadable: {log_path}")
        return None

    latest = extract_latest_valid(lines)
    if not latest:
        print(f"No valid JSON records found in the last {tail} lines of {log_path}")
        return None

    pretty_print(latest)
    return latest


# -----------------------------
# CLI Entry Point
# -----------------------------
def main():
    parser = argparse.ArgumentParser(description="AI Advisor — Analyze and give advice from fusion agent results.")
    parser.add_argument("--tail", type=int, default=10, help="Number of log lines to inspect from the end.")
    parser.add_argument("--path", type=str, help="Optional custom path to the results log file.")
    args = parser.parse_args()

    log_path = Path(args.path) if args.path else DEFAULT_LOG_PATH
    give_advice(log_path, args.tail)


if __name__ == "__main__":
    main()
