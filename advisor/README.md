# Advisor Agent

The `advisor` module provides actionable mental health advice based on the latest results from the fusion agent. It interprets risk scores and statuses, and displays recommendations in a user-friendly, color-coded format.

## Features
- **Reads fusion agent results** from a JSONL log
- **Displays latest assessment** with timestamp, risk status, and detected emotions
- **Gives contextual advice** based on risk level (High/Moderate/Mild/Low)
- **Rich terminal output** (with `rich` library) or plain text fallback
- **CLI options** for log path and history depth

## How It Works
1. Reads the last N lines from the fusion agent's `results_log.jsonl`.
2. Extracts the most recent valid assessment record.
3. Displays a summary table and advice panel (color-coded if `rich` is installed).
4. Advice is tailored to the detected risk level.

## Usage
### Basic
```bash
python -m advisor.main
```

### Options
- `--tail N` — Show the last N records (default: 10)
- `--path PATH` — Use a custom log file path

Example:
```bash
python -m advisor.main --tail 20 --path "C:/path/to/results_log.jsonl"
```

## Output Example
- Timestamp, risk status, risk score, detected emotion, wearable category
- Advice panel with recommendations (color-coded)

## Integration
- Reads from: `fusion_agent/results_log.jsonl`
- Run the fusion agent first to generate results

## Dependencies
- Python 3.8+
- Optional: `rich` for enhanced terminal output

---
