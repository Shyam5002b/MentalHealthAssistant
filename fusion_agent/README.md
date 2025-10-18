# Fusion Agent

The `fusion_agent` combines outputs from the text and wearable agents to provide a holistic mental health risk assessment. It fuses emotional and physiological indicators, logs results, and supports batch and programmatic use.

## Features
- **Fuses text and wearable analysis** for a comprehensive risk score
- **Logs all results** to a JSONL file for traceability and batch analysis
- **Supports batch testing** via external scripts
- **CLI and function-based usage**

## How It Works
1. **Text agent** analyzes user input for emotional state (e.g., depression, anxiety).
2. **Wearable agent** analyzes physiological data (e.g., heart rate, sleep, steps).
3. **Fusion logic** combines both using weighted risk mapping and outputs a final risk score and status (Low/Mild/Moderate/High Risk).
4. **Results are logged** in `results_log.jsonl`.

## Input Example
```python
from fusion_agent.main import fuse_agents_with_inputs

text = "I feel overwhelmed and anxious."
wearable = {
    "avg_HR": 98,
    "avg_sleep_duration": 6,
    "avg_sleep_efficiency": 0.7,
    "avg_waso": 60,
    "daily_steps": 3500,
    "daily_calories": 1600
}
result = fuse_agents_with_inputs(text, wearable)
print(result)
```

## Output Example
- `timestamp`: Date/time of assessment
- `text_agent_output`: Result from text agent
- `wearable_agent_output`: Result from wearable agent
- `fusion_result`: Final risk score, status, and interpretation

## Batch Testing
Use the provided `batch_fusion_test.py` script to run multiple test cases and populate the log for analysis.

## Log File
All results are appended to:
```
fusion_agent/results_log.jsonl
```
Each line is a JSON object with the full assessment record.

## CLI Usage
You can run the fusion agent directly:
```bash
python -m fusion_agent.main
```

## Dependencies
- Python 3.8+
- `text_agent` and `wearable_agent` modules

---
