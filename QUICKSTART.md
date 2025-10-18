# 🚀 Quick Start Guide

Get up and running with the Prompt Intelligence Engine in 5 minutes!

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## ⚡ Installation

### Step 1: Navigate to the project directory

```bash
cd prompt-intelligence-engine
```

### Step 2: Create a virtual environment (recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

## 🎮 Running PIE

### Interactive Mode

Start the interactive CLI:

```bash
python main.py
```

You'll see:
```
════════════════════════════════════════════════════════════════════
              🧠 PROMPT INTELLIGENCE ENGINE
════════════════════════════════════════════════════════════════════
Claude-Inspired Prompt Refinement System
Model-Agnostic | Open Source | Powerful
```

### Command Line Mode

Process a single prompt:

```bash
python main.py "create a sunset photograph"
```

## 📚 Basic Commands

Once in interactive mode:

| Command | Description |
|---------|-------------|
| `[type your prompt]` | Refine your prompt |
| `detailed` | Toggle detailed analysis mode |
| `report` | Toggle full report mode |
| `help` | Show help information |
| `clear` | Clear the screen |
| `exit` or `quit` | Exit the application |

## 💡 Example Session

```
PIE> create a photo of a cat

⚙️  Processing...

📝 Original: create a photo of a cat
════════════════════════════════════════════════════════════════════

✨ REFINED VARIANTS:

Variant 1 [B]
Score: ████████████████░░░░ 0.78
Create a photo of a cat. [neutral tone, image context]. 
Use high resolution, professional composition

Variant 2 [B]
Score: ███████████████░░░░░ 0.76
Context: image generation with neutral tone. Requirements: 
Use high resolution, professional composition...

Variant 3 [B]
Score: ██████████████░░░░░░ 0.72
Create a neutral image about cat. Original intent: create a 
photo of a cat...

🏆 Best: Variant 1 (Score: 0.78)
════════════════════════════════════════════════════════════════════
```

## 🎯 Try These Examples

### Image Generation
```
PIE> professional photograph of a sunset over mountains
```

### Creative Writing
```
PIE> write a science fiction story about time travel
```

### Code Generation
```
PIE> Python function to validate email addresses
```

### With Detailed Analysis
```
PIE> detailed
PIE> fantasy landscape painting
```

## 🔧 Running Examples

Run the example usage script to see all features:

```bash
python example_usage.py
```

This will demonstrate:
- Basic refinement
- Detailed analysis
- Prompt comparison
- Batch processing
- Different modalities
- Score analysis

## 🧪 Running Tests

Verify everything is working:

```bash
pytest tests/ -v
```

Run with coverage:

```bash
pytest tests/ --cov=core --cov=models
```

## 📖 Next Steps

1. **Read the full README**: Check out `README.md` for comprehensive documentation
2. **Experiment**: Try different types of prompts and modes
3. **Customize**: Edit `data/styles.json` and `data/templates.json` to add your own presets
4. **Integrate**: Use PIE programmatically in your own projects (see `example_usage.py`)

## 🐛 Troubleshooting

### Import Errors
```bash
# Make sure you're in the virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Command Not Found
```bash
# Make sure you're in the project directory
cd prompt-intelligence-engine

# Use python or python3 depending on your system
python3 main.py
```

### No Module Named 'core'
```bash
# Run from the project root directory, not from inside core/
cd ..  # if you're inside a subdirectory
python main.py
```

## 💬 Getting Help

- Type `help` in the interactive CLI
- Check the full documentation in `README.md`
- Run examples: `python example_usage.py`

## 🎉 You're Ready!

Start refining your prompts and getting better AI outputs!

```bash
python main.py
```

Happy prompting! 🧠✨
