# Wearable Agent

The `wearable_agent` is a Python module for predicting stress severity categories from wearable device metrics. It uses a trained XGBoost model, a scaler, and a label encoder to process physiological and activity data, and outputs both a predicted category and probability distribution, with optional adjustments for extreme values.

## Features

- **Predicts stress severity**: Outputs one of `Low`, `Mild`, `Moderate`, or `High` based on input metrics.
- **Probability adjustment**: Supports temperature scaling and class boosting for probability outputs.
- **Rule-based adjustment**: Automatically increases severity for extreme physiological values.
- **Batch and single prediction**: Can be used in scripts or interactively.

## Input Data

The agent expects a dictionary with the following keys (all numeric):

- `avg_HR`: Average heart rate
- `avg_sleep_duration`: Average sleep duration (hours)
- `avg_sleep_efficiency`: Sleep efficiency (0–1)
- `avg_waso`: Wake after sleep onset (minutes)
- `daily_steps`: Daily step count
- `daily_calories`: Daily calories burned

## Usage

```python
from wearable_agent.main import analyze_wearable

sample = {
    'avg_HR': 145,
    'avg_sleep_duration': 4.5,
    'avg_sleep_efficiency': 0.55,
    'avg_waso': 70,
    'daily_steps': 2000,
    'daily_calories': 1400,
}

# Optional: control probability adjustment
result = analyze_wearable(
    sample,
    proba_temperature=0.9,         # Sharpen probabilities (T < 1)
    adjusted_class_boost=1.3       # Boost adjusted class
)
print(result)
```

### Output

- `predicted_category`: Final severity label (after rule-based adjustment)
- `probabilities`: Adjusted class probabilities (percent)
- `_raw_probabilities`: Original model probabilities (percent, for internal/debug use)

## Probability Adjustment

- **Temperature scaling** (`proba_temperature`): T < 1 sharpens, T > 1 flattens, T = 1 is no-op.
- **Class boost** (`adjusted_class_boost`): Multiplies the probability of the adjusted class before normalization.

If not specified, the agent automatically applies stronger adjustments for more extreme input values.

## Model Files

The following files must be present in the `wearable_agent/` directory:

- `stress_model_xgb.pkl` (XGBoost model)
- `scaler.pkl` (feature scaler)
- `label_encoder.pkl` (label encoder)

If these files are missing, the agent will raise an error.

## Data

A sample dataset (`clean_dataset.csv`) is included for reference and reproducibility. It contains anonymized wearable and survey data with columns such as:

- `avg_HR`, `avg_sleep_duration`, `avg_sleep_efficiency`, `avg_waso`, `daily_steps`, `daily_calories`, and various survey scores.

## Example CLI Usage

You can run the module directly for a sample prediction:

```bash
python -m wearable_agent.main
```

## File Structure

- `main.py` — Main logic for prediction and adjustment
- `__init__.py` — Package marker
- `clean_dataset.csv` — Example dataset
- `README.md` — This documentation

---
