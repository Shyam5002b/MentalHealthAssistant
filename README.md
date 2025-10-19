# 🧠 AI Health Monitoring System 

A multi-agent AI system that fuses emotional text analysis with physiological wearable data to assess mental health risk levels. This system combines sentiment analysis from social media/journal text with wearable health metrics to provide comprehensive mental health insights.

## 🌟 Features

- **Multi-Agent Architecture**: Three specialized agents work together:
  - **Text Agent**: Analyzes emotional content from text using fine-tuned DistilBERT
  - **Wearable Agent**: Predicts stress levels from health metrics using XGBoost
  - **Fusion Agent**: Combines both analyses for comprehensive risk assessment
- **Interactive Web Interface**: Built with Gradio for easy simulation and testing
- **Real-time Risk Assessment**: Categorizes mental health risk as Low, Mild, Moderate, or High
- **Personalized Advice**: Provides context-aware recommendations and support messages
- **Historical Tracking**: Stores results in JSONL format for longitudinal analysis

## 📋 Table of Contents

- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Agents Overview](#agents-overview)
- [API Reference](#api-reference)
- [Data Requirements](#data-requirements)
- [Examples](#examples)
- [Contributing](#contributing)
- [License](#license)

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Gradio Web Interface                    │
│                      (simulate.py)                          │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                     Fusion Agent                            │
│          Combines text + wearable analysis                  │
│          Calculates risk score & provides advice            │
└──────────┬──────────────────────────────────┬───────────────┘
           │                                  │
           ▼                                  ▼
┌──────────────────────┐          ┌──────────────────────────┐
│    Text Agent        │          │   Wearable Agent         │
│  DistilBERT Model    │          │   XGBoost Classifier     │
│  Sentiment Analysis  │          │   Stress Prediction      │
└──────────────────────┘          └──────────────────────────┘
           │                                  │
           ▼                                  ▼
┌──────────────────────┐          ┌──────────────────────────┐
│  Social Media/       │          │  Health Metrics:         │
│  Journal Text        │          │  - Heart Rate            │
│                      │          │  - Sleep Duration        │
│                      │          │  - Steps, Calories       │
└──────────────────────┘          └──────────────────────────┘
```

## 🚀 Installation

### Prerequisites

- Python 3.13+ (tested on Python 3.13.3)
- pip package manager
- At least 2GB of free disk space (for ML models)

### Step 1: Clone or Download the Repository

```bash
cd "c:\Users\justi\Downloads\AI_v5.3(gradio added)\AI_v5.3"
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- `gradio` - Web interface
- `transformers` - NLP models
- `numpy`, `pandas` - Data processing
- `scikit-learn` - ML utilities
- `xgboost` - Wearable agent classifier
- `joblib` - Model serialization

### Step 3: Verify Installation

```bash
python -c "import gradio, transformers, xgboost; print('✅ All dependencies installed successfully!')"
```

## 🎯 Usage

### Running the Web Interface

Launch the interactive Gradio interface:

```bash
python simulate.py
```

Or using module syntax:

```bash
python -m simulate
```

This will:
1. Start a local web server (usually at `http://127.0.0.1:7860`)
2. Create a public share link (if `share=True`)
3. Open the interface in your default browser

### Running Individual Agents (Testing/Development)

You can test each agent independently using Python's module execution:

**Text Agent:**
```bash
python -m text_agent.main
```
Output: Analyzes a sample text and prints sentiment analysis result

**Wearable Agent:**
```bash
python -m wearable_agent.main
```
Output: Analyzes sample wearable metrics and prints stress prediction

**Fusion Agent:**
```bash
python -m fusion_agent.main
```
Output: Runs a complete fusion analysis with sample data and saves to `results_log.jsonl`


### Using the Web Interface

1. **Enter Text Input**: Describe your current emotional state
   - Example: "I feel anxious and stressed today"
   
2. **Set Physiological Metrics**:
   - Average Heart Rate (50-160 bpm)
   - Average Sleep Duration (3-10 hours)
   - Daily Steps (1000-15000)
   - Daily Calories Burned (800-3000)

3. **View Results**:
   - Text analysis label (normal, anxiety, depression, suicidal, etc.)
   - Wearable analysis category (Low, Mild, Moderate, High)
   - Overall risk level and score
   - Personalized interpretation and advice

### Programmatic Usage

#### Using Individual Agents

**Text Agent:**
```python
from text_agent.main import analyze_text

result = analyze_text("I feel hopeless and tired of everything")
print(result)
# Output: {'agent': 'text_agent', 'label': 'depression', 'score': 0.85}
```

**Wearable Agent:**
```python
from wearable_agent.main import analyze_wearable

data = {
    'avg_HR': 95,
    'avg_sleep_duration': 6.5,
    'avg_sleep_efficiency': 0.85,
    'avg_waso': 45,
    'daily_steps': 8000,
    'daily_calories': 1800
}

result = analyze_wearable(data)
print(result)
# Output: {'agent': 'wearable_agent', 'predicted_category': 'Low', 'probabilities': {...}}
```

**Fusion Agent:**
```python
from fusion_agent.main import fuse_agents

record = fuse_agents(
    text_input="I feel anxious and stressed today",
    avg_HR=95,
    avg_sleep_duration=7.5,
    avg_sleep_efficiency=0.85,
    avg_waso=45,
    daily_steps=8000,
    daily_calories=1800
)

print(record['fusion_result'])
```


## 📁 Project Structure

```
AI_v5.3/
├── simulate.py                 # Main Gradio web interface
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── text_agent/                 # Text analysis module
│   ├── __init__.py
│   ├── main.py                 # Text analysis logic
│   └── sentiment-analysis-model/
│       ├── config.json
│       ├── model.safetensors   # Fine-tuned DistilBERT
│       ├── tokenizer.json
│       └── vocab.txt
│
├── wearable_agent/             # Wearable data analysis module
│   ├── __init__.py
│   ├── main.py                 # Wearable analysis logic
│   ├── README.md               # Wearable agent documentation
│   ├── clean_dataset.csv       # Training dataset (1219 records)
│   ├── stress_model_xgb.pkl    # XGBoost classifier
│   ├── scaler.pkl              # Feature scaler
│   └── label_encoder.pkl       # Label encoder
│
├── fusion_agent/               # Agent fusion & orchestration
│   ├── __init__.py
│   ├── main.py                 # Fusion logic
│   └── results_log.jsonl       # Assessment history
│
```

## 🤖 Agents Overview

### 1. Text Agent

**Purpose**: Analyzes emotional content from text input

**Technology**: 
- Fine-tuned DistilBERT model
- Hugging Face Transformers pipeline

**Input**: Natural language text (social media posts, journal entries, etc.)

**Output**:
- `label`: Emotional category (normal, anxiety, depression, suicidal, sad, fear, anger)
- `score`: Confidence score (0-1)

**Model Location**: `text_agent/sentiment-analysis-model/`

### 2. Wearable Agent

**Purpose**: Predicts stress levels from physiological metrics

**Technology**:
- XGBoost classifier
- Scikit-learn preprocessing

**Input Features**:
- `avg_HR`: Average heart rate (bpm)
- `avg_sleep_duration`: Sleep duration (hours)
- `avg_sleep_efficiency`: Sleep quality (0-1)
- `avg_waso`: Wake After Sleep Onset (minutes)
- `daily_steps`: Step count
- `daily_calories`: Calories burned

**Output**:
- `predicted_category`: Stress level (Low, Mild, Moderate, High)
- `probabilities`: Class probabilities (%)

**Features**:
- Automatic extreme condition detection
- Adjustable probability calibration
- Heuristic fallback if model files are missing

**Model Files**: 
- `stress_model_xgb.pkl`
- `scaler.pkl`
- `label_encoder.pkl`

### 3. Fusion Agent

**Purpose**: Combines text and wearable analyses for holistic assessment

**Fusion Strategy**:
```python
risk_score = 0.6 × text_severity + 0.4 × wearable_severity
```

**Risk Categories**:
- **High Risk** (≥0.8): Severe distress detected
- **Moderate Risk** (0.6-0.8): Elevated stress symptoms
- **Mild Risk** (0.4-0.6): Mild signs of stress
- **Low Risk** (<0.4): Appears stable

**Output**:
- Risk score and status
- Contextual interpretation
- Personalized warnings and advice
- Comforting messages
- Timestamp and full agent outputs

**Storage**: Results are appended to `fusion_agent/results_log.jsonl`


## 📖 API Reference

### `analyze_text(text: str) -> dict`

Analyzes emotional content from text.

**Parameters**:
- `text` (str): Input text to analyze

**Returns**:
```python
{
    "agent": "text_agent",
    "label": str,      # Padded to 10 chars
    "score": float     # Confidence (0-1)
}
```

### `analyze_wearable(data: dict, proba_temperature: float = None, adjusted_class_boost: float = None) -> dict`

Predicts stress from wearable metrics.

**Parameters**:
- `data` (dict): Dictionary with keys:
  - `avg_HR`: float
  - `avg_sleep_duration`: float
  - `avg_sleep_efficiency`: float (default: 0.8)
  - `avg_waso`: float (default: 50)
  - `daily_steps`: int
  - `daily_calories`: int
- `proba_temperature` (float, optional): Temperature scaling (< 1 = sharper, > 1 = flatter)
- `adjusted_class_boost` (float, optional): Boost factor for adjusted class

**Returns**:
```python
{
    "agent": "wearable_agent",
    "predicted_category": str,    # Low, Mild, Moderate, High
    "probabilities": dict         # Class probabilities (%)
}
```

### `fuse_agents(...) -> dict`

Fuses text and wearable analyses.

**Parameters**:
- `text_input` (str): Text to analyze
- `avg_HR` (float): Heart rate
- `avg_sleep_duration` (float): Sleep hours
- `avg_sleep_efficiency` (float): Sleep quality (default: 0.8)
- `avg_waso` (float): Wake minutes (default: 50)
- `daily_steps` (int): Step count
- `daily_calories` (int): Calories burned

**Returns**:
```python
{
    "timestamp": str,
    "text_agent_output": dict,
    "wearable_agent_output": dict,
    "fusion_result": {
        "risk_score": float,
        "status": str,
        "interpretation": str,
        "explanation": str
    }
}
```


## 📊 Data Requirements

### Text Data
- Any natural language text (English)
- Examples: tweets, journal entries, chat messages
- Recommended length: 10-500 characters

### Wearable Data

| Metric | Range | Unit | Notes |
|--------|-------|------|-------|
| Heart Rate | 50-160 | bpm | Resting or average daily HR |
| Sleep Duration | 3-10 | hours | Total sleep time |
| Sleep Efficiency | 0.6-1.0 | ratio | Time asleep / time in bed |
| WASO | 0-100 | minutes | Wake After Sleep Onset |
| Daily Steps | 1000-15000 | steps | Total daily steps |
| Daily Calories | 800-3000 | kcal | Active calories burned |

**Extreme Thresholds** (trigger severity adjustments):
- HR > 140 bpm
- Sleep < 5 hours
- Sleep efficiency < 0.6
- WASO > 60 minutes


## 💡 Examples

### Example 1: High Risk Detection

**Input**:
```python
text = "I can't take it anymore. Everything feels pointless."
metrics = {
    'avg_HR': 145,
    'avg_sleep_duration': 4.0,
    'avg_sleep_efficiency': 0.55,
    'avg_waso': 70,
    'daily_steps': 2000,
    'daily_calories': 1200
}
```

**Output**:
```
⚠️ Risk Level: High Risk
📊 Risk Score: 0.92

🧠 User is at High Risk based on emotional and physiological indicators.

🔍 Warning: Text shows emotional distress (suicidal). Elevated heart rate detected (145 bpm). 
Short sleep duration may affect emotional stability. Low activity levels can contribute to fatigue.

💡 Advice: ⚠️ If you feel unsafe, please reach out immediately to a suicide helpline or local 
emergency number. Try to get at least 7 hours of sleep. Go for a 30-minute walk to improve energy.

Remember, you're not alone. Support is available. 💛
```

### Example 2: Low Risk (Healthy State)

**Input**:
```python
text = "Had a great day today! Feeling energized and positive."
metrics = {
    'avg_HR': 72,
    'avg_sleep_duration': 7.5,
    'avg_sleep_efficiency': 0.88,
    'avg_waso': 30,
    'daily_steps': 10000,
    'daily_calories': 2100
}
```

**Output**:
```
⚠️ Risk Level: Low Risk
📊 Risk Score: 0.15

🧠 User is at Low Risk based on emotional and physiological indicators.

🔍 Warning: No abnormal indicators found.
💡 Advice: Keep maintaining healthy habits!

You're doing well! Keep taking care of yourself. 🌟
```


## 🔧 Configuration

### Adjusting Fusion Weights

Edit `fusion_agent/main.py`:

```python
# Default: 60% text, 40% wearable
fused_risk = 0.6 * text_sev + 0.4 * wearable_sev

# Example: Equal weight
fused_risk = 0.5 * text_sev + 0.5 * wearable_sev
```

### Customizing Risk Thresholds

Edit `fusion_agent/main.py`:

```python
if fused_risk >= 0.8:
    final_status = "High Risk"
elif fused_risk >= 0.6:
    final_status = "Moderate Risk"
# ... adjust as needed
```

### Wearable Agent Probability Tuning

```python
from wearable_agent.main import analyze_wearable

# Make predictions more confident
result = analyze_wearable(data, proba_temperature=0.7)

# Make predictions more uncertain
result = analyze_wearable(data, proba_temperature=1.3)

# Boost adjusted class probability
result = analyze_wearable(data, adjusted_class_boost=2.0)
```

## 🛠️ Troubleshooting

### Import Errors

**Problem**: `ModuleNotFoundError: No module named 'transformers'`

**Solution**:
```bash
pip install -r requirements.txt
```

### Model Files Missing

**Problem**: `FileNotFoundError: stress_model_xgb.pkl not found`

**Solution**: Ensure all `.pkl` files are in `wearable_agent/` directory

**Fallback**: The wearable agent includes a heuristic fallback if models are missing

### Gradio Share Link Issues

**Problem**: Share link not working

**Solution**: 
1. Check firewall settings
2. Try setting `share=False` in `simulate.py` for local-only access
3. Use the local URL instead: `http://127.0.0.1:7860`

## 📚 Dependencies

Core dependencies (see `requirements.txt`):

- **gradio** (5.49.1): Web interface framework
- **numpy** (2.3.0): Numerical computing
- **pandas** (2.3.0): Data manipulation
- **transformers** (4.56.1): NLP models and pipelines
- **joblib** (1.5.1): Model serialization
- **scikit-learn** (1.6.1): ML preprocessing and utilities
- **xgboost** (3.0.2): Gradient boosting classifier

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

1. **Model Enhancement**:
   - Fine-tune models on larger datasets
   - Add support for multiple languages
   - Improve stress category granularity

2. **Feature Additions**:
   - Add more wearable metrics (SpO2, HRV, etc.)
   - Implement longitudinal trend analysis
   - Add user authentication and profiles

3. **UI/UX**:
   - Add visualization charts
   - Implement historical dashboard
   - Mobile-responsive design

4. **Documentation**:
   - Add training notebooks
   - Create API documentation
   - Write deployment guides

## ⚠️ Disclaimer

**This system is for educational and research purposes only.** It is NOT a substitute for professional mental health care. If you or someone you know is experiencing a mental health crisis:

- �� **India**: AASRA Suicide Prevention Helpline: 9820466726
- 🇮🇳 **India**: Vandrevala Foundation: 1860-2662-345 / 1800-2333-330 (24x7 Toll-Free)
- �� **India**: iCall Psychosocial Helpline: 9152987821 (Monday-Saturday, 8 AM - 10 PM)
- 🇮🇳 **India**: Sneha Foundation: 044-24640050 (24x7)
- 🌍 **International**: [findahelpline.com](https://findahelpline.com)

Always consult qualified healthcare professionals for mental health concerns.

## 📄 License

This project is provided as-is for educational purposes. Please ensure compliance with:
- Model licenses (DistilBERT, XGBoost)
- Data privacy regulations (GDPR, HIPAA if applicable)
- Healthcare software regulations in your jurisdiction

## 👥 Authors

AI Health Monitoring System v5.3

## 🙏 Acknowledgments

- Hugging Face for Transformers library
- Gradio team for the web interface framework
- XGBoost contributors
- DistilBERT model developers

---

**Version**: 5.3  
**Last Updated**: October 2025  
**Python**: 3.13+  
**Status**: Active Development

For questions or issues, please open an issue in the repository or contact the development team.
