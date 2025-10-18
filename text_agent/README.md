# Text Agent

The `text_agent` uses a fine-tuned DistilBERT model to analyze user input text for mental health signals such as depression, anxiety, or suicidal ideation.

## Features
- **Transformer-based sentiment/emotion analysis**
- **Fine-tuned for mental health categories**
- **Returns label and confidence score**
- **Easy integration with other agents**

## How It Works
- Loads a model and tokenizer from `text_agent/sentiment-analysis-model/`
- Runs a classification pipeline on input text
- Outputs a label (e.g., depression, anxiety, normal, suicidal) and a confidence score

## Input Example
```python
from text_agent.main import analyze_text

sample = "I am tired of everything and feel hopeless."
result = analyze_text(sample)
print(result)
```

## Output Example
- `agent`: Always "text_agent"
- `label`: Predicted category (padded for uniformity)
- `score`: Confidence (0–1)

## Model Files
The following must be present in `text_agent/sentiment-analysis-model/`:
- `config.json`, `model.safetensors`, `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `vocab.txt`

## CLI Usage
You can run the text agent directly:
```bash
python -m text_agent.main
```

## Dependencies
- Python 3.8+
- `transformers` library

---
