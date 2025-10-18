
# fusion_agent/main.py

import json
import sys
from datetime import datetime
from pathlib import Path

# Add parent directory to path to allow imports of sibling packages
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from text_agent.main import analyze_text
from wearable_agent.main import analyze_wearable

severity_map = {
    "Low": 0.2, "Mild": 0.4, "Moderate": 0.7, "High": 1.0,
    "normal": 0.1, "anxiety": 0.7, "depression": 0.8, "suicidal": 1.0
}

STORAGE_FILE = Path(__file__).resolve().parent / "results_log.jsonl"

def show_results_info(tail: int = 20):
    """Print existence, path, size, number of records, and a short summary of the latest record.

    This deliberately avoids printing raw JSON lines.
    """
    if not STORAGE_FILE.exists():
        print(f"Results file not found at expected path: {STORAGE_FILE}")
        return

    info = STORAGE_FILE.stat()
    # Count records as number of lines
    with open(STORAGE_FILE, 'r', encoding='utf-8') as f:
        # read only last chunk; safe for modest files
        lines = f.readlines()
    record_count = len(lines)

    print(f"Results file: {STORAGE_FILE}\nSize: {info.st_size} bytes\nRecords: {record_count}")

    if record_count == 0:
        print("No records to summarize.")
        return

    # Parse last non-empty line to summarize
    for line in reversed(lines):
        line = line.strip()
        if not line:
            continue
        try:
            last_record = json.loads(line)
            break
        except json.JSONDecodeError:
            last_record = None
            continue

    if not last_record:
        print("No valid JSON record found in the file to summarize.")
        return

    ts = last_record.get('timestamp', 'unknown')
    status = last_record.get('fusion_result', {}).get('status', 'unknown')
    risk = last_record.get('fusion_result', {}).get('risk_score', 'unknown')

    print(f"Latest summary -> Timestamp: {ts} | Status: {status} | Risk score: {risk}")

def fuse_agents_with_inputs(text_input, wearable_input):
    """
    Fuse the outputs of text_agent and wearable_agent given external inputs.
    Args:
        text_input (str): Input text for text_agent
        wearable_input (dict): Input dict for wearable_agent
    Returns:
        dict: The combined fusion record
    """
    text_result = analyze_text(text_input)
    wearable_result = analyze_wearable(wearable_input)

    # Numeric fusion
    text_sev = severity_map.get(text_result["label"].strip().lower(), 0.5)
    wearable_sev = severity_map.get(wearable_result["predicted_category"], 0.5)
    fused_risk = 0.7 * text_sev + 0.3 * wearable_sev

    # Categorize
    if fused_risk >= 0.8:
        final_status = "High Risk"
    elif fused_risk >= 0.6:
        final_status = "Moderate Risk"
    elif fused_risk >= 0.4:
        final_status = "Mild Risk"
    else:
        final_status = "Low Risk"

    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "text_agent_output": text_result,
        "wearable_agent_output": wearable_result,
        "fusion_result": {
            "risk_score": round(fused_risk, 3),
            "status": final_status,
            "interpretation": f"User is at {final_status} based on emotional and physiological indicators."
        }
    }

    # Store in JSONL
    STORAGE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(STORAGE_FILE, "a") as f:
        f.write(json.dumps(record) + "\n")

    print("\n=== Final Combined Output ===")
    print(json.dumps(record, indent=2))
    return record

def fuse_agents():
    # Example default inputs
    text_input = "I love myself"
    wearable_input = {
        "avg_HR": 120, "avg_sleep_duration": 7,
        "avg_sleep_efficiency": 0.8, "avg_waso": 50,
        "daily_steps": 4000, "daily_calories": 1400
    }
    return fuse_agents_with_inputs(text_input, wearable_input)

if __name__ == "__main__":
    fuse_agents()
    print()
    # show_results_info()
