# Advisor Agent

The advisor agent provides personalized mental health advice based on the latest fusion agent assessment results.

## Features

- 🎨 **Rich terminal display** with colored tables and panels
- 📊 **Comprehensive metrics** showing all agent outputs
- 🎯 **Risk-based color coding** (red for high risk, yellow for moderate, green for low)
- 💡 **Contextual advice** tailored to detected risk levels
- 🔧 **CLI options** for flexibility

## Requirements

```bash
pip install rich
```

## Usage

### Basic usage
```powershell
python -m advisor.main
```

### Advanced options
```powershell
# Inspect more historical records (last 20 lines)
python -m advisor.main --tail 20

# Use a custom log file path
python -m advisor.main --path "C:\custom\path\results.jsonl"
```

## Display Components

### Assessment Table
Shows:
- 📅 Timestamp of the assessment
- 🎯 Overall risk status (Low/Mild/Moderate/High Risk)
- 📊 Numerical risk score (0.0 - 1.0)
- 💬 Detected emotion from text analysis
- 🔍 Text agent confidence score
- ⌚ Wearable-based stress category

### Advice Panel
Color-coded recommendations:
- 🚨 **Red border** (High Risk): Immediate professional help recommended
- ⚠️ **Yellow border** (Moderate Risk): Rest and support suggested
- ℹ️ **Blue border** (Mild Risk): Self-care and monitoring
- ✅ **Green border** (Low/Stable): Maintain healthy routines

## Fallback Mode

If the `rich` library is not installed, the advisor automatically falls back to plain text output while preserving all functionality.

## Integration

The advisor reads from the fusion agent's results log:
```
fusion_agent/results_log.jsonl
```

Run the fusion agent first to generate assessment data:
```powershell
python -m fusion_agent.main
```

Then view the advice:
```powershell
python -m advisor.main
```
