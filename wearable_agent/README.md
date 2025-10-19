# Wearable Agent

The wearable agent predicts stress category from wearable metrics and now supports adjustable output probabilities.

## Probability adjustments

Two optional knobs are available in `analyze_wearable`:

- `proba_temperature: Optional[float]` — Temperature scaling applied to the probability vector. T < 1 sharpens (more confident), T > 1 flattens (more uncertain), T = 1 is no-op. If omitted, an automatic T is chosen based on detected extremes.
- `adjusted_class_boost: Optional[float]` — Multiplicative boost applied to the adjusted class (after rules), followed by renormalization. If omitted, an automatic factor is chosen based on detected extremes.

Defaults:
- Strong adjustment (>=2 extreme flags or very high HR/very short sleep): T=0.85, boost=1.5
- Mild adjustment (one extreme flag): T=0.95, boost=1.2
- No adjustment: T=1.0, boost=1.0

Returned fields:
- `predicted_category` — severity label after rule-based adjustments
- `probabilities` — adjusted class probabilities (percent)
- `raw_probabilities` — original model probabilities before adjustment (percent)

## Example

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

# Explicit probability controls (optional)
res = analyze_wearable(sample, proba_temperature=0.9, adjusted_class_boost=1.3)
print(res)
```

Note: The agent expects the following files inside `wearable_agent/`:
- `stress_model_xgb.pkl`
- `scaler.pkl`
- `label_encoder.pkl`

Update the code paths if these are located elsewhere.
