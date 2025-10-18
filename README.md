# 🧠 Prompt Intelligence Engine (PIE)

**Claude-Inspired Prompt Engineering Pipeline**  
*Open-Source • Model-Agnostic • Powerful*

---

## 📖 Overview

The Prompt Intelligence Engine (PIE) is an open-source prompt refinement system inspired by Anthropic Claude's prompt engineering pipeline. It analyzes, refines, and scores your prompts to help you get better results from AI models like GPT-4, Claude, Stable Diffusion, Runway ML, and more.

### ✨ Key Features

- **🔍 Intelligent Analysis**: Detects modality (image/text/code), tone, intent, and complexity
- **✏️ Smart Refinement**: Expands and enhances prompts with structured rules
- **📊 Quality Scoring**: Multi-metric scoring system with detailed breakdowns
- **📈 Comprehensive Evaluation**: Provides grades, feedback, and actionable recommendations
- **🎯 Multiple Variants**: Generates 3+ refined versions ranked by quality
- **📝 Detailed Reports**: Full evaluation reports with strengths and weaknesses
- **💾 Interaction Logging**: Saves history for analysis and improvement
- **🔌 Model-Agnostic**: Works with any AI model or API

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/prompt-intelligence-engine.git
cd prompt-intelligence-engine

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```bash
# Run the interactive CLI
python main.py

# Or process a prompt directly
python main.py "Create a sunset photograph"
```

---

## 💡 Usage Examples

### Example 1: Image Generation Prompt

**Input:**
```
cat photo
```

**PIE Output:**
```
Variant 1 (Score: 0.85):
A professional photograph of a majestic cat with detailed fur texture, 
in natural lighting, high resolution, photorealistic style. [neutral tone, 
image context]. Use high resolution, professional composition

Variant 2 (Score: 0.82):
Context: image generation with neutral tone. Requirements: Use high resolution, 
professional composition. A professional photograph of a majestic cat...

Variant 3 (Score: 0.80):
Create a neutral image about cat. Original intent: cat photo. Style note: 
Use high resolution, professional composition
```

### Example 2: Code Prompt

**Input:**
```
sort function
```

**PIE Output:**
```
Variant 1 (Score: 0.78):
Develop a Python function that sorts a list efficiently using quicksort. 
Include proper error handling, add docstrings for documentation, and 
optimize for performance. Include unit tests.
```

### Example 3: Creative Writing

**Input:**
```
write about space
```

**PIE Output:**
```
Variant 1 (Score: 0.76):
Write a detailed article about space exploration, including historical 
context, current missions, and future possibilities. Use engaging language 
and include specific examples. Target audience: general readers interested 
in science.
```

---

## 🏗️ Architecture

### Project Structure

```
prompt-intelligence-engine/
│
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── main.py                   # CLI entry point
│
├── core/                     # Core engine modules
│   ├── __init__.py
│   ├── pipeline.py          # Orchestrates the full pipeline
│   ├── analyzer.py          # Detects modality, intent, tone
│   ├── refiner.py           # Expands and rewrites prompts
│   ├── scorer.py            # Multi-metric scoring system
│   ├── evaluator.py         # Evaluates effectiveness
│   └── utils.py             # Shared utilities
│
├── models/                   # ML models and utilities
│   ├── __init__.py
│   ├── vectorizer.py        # Embedding-based similarity
│   ├── ngram_model.py       # Statistical text model
│   └── examples.json        # Example prompts for learning
│
├── data/                     # Configuration and data
│   ├── styles.json          # Style presets
│   ├── templates.json       # Prompt templates
│   └── logs/                # Interaction logs
│
└── tests/                    # Test suite
    ├── test_pipeline.py
    ├── test_refiner.py
    └── test_scorer.py
```

### Pipeline Flow

```
User Input → Analyzer → Refiner → Scorer → Evaluator → Output
              ↓          ↓         ↓         ↓
           Modality   Variants  Scores   Feedback
           Intent     Context   Rankings Reports
           Tone       Structure Metrics  Suggestions
```

---

## 🎯 Modes of Operation

### 1. Normal Mode (Default)
- Quick refinement with 3 variants
- Scores displayed as visual bars
- Best variant highlighted

```bash
PIE> create a logo
```

### 2. Detailed Mode
- Full analysis breakdown
- Score metrics explained
- Improvement suggestions
- Comparison with original

```bash
PIE> detailed
✓ Detailed mode enabled

PIE> create a logo
```

### 3. Report Mode
- Comprehensive evaluation report
- Strengths and weaknesses
- Best practices for the modality
- Actionable recommendations

```bash
PIE> report
✓ Report mode enabled

PIE> create a logo
```

---

## 📊 Scoring System

PIE uses a multi-metric scoring system (0.0 - 1.0):

- **Length Score** (15%): Optimal length (50-200 chars)
- **Structure Score** (20%): Descriptive keywords and connectors
- **Specificity Score** (20%): Concrete details and modifiers
- **Clarity Score** (15%): Absence of vague or unclear terms
- **Complexity Score** (15%): Vocabulary richness
- **Action Score** (15%): Clear intent with action verbs

### Score Interpretation

| Score    | Grade | Quality        |
|----------|-------|----------------|
| 0.90+    | A+    | Excellent      |
| 0.80-0.89| A     | Very Good      |
| 0.70-0.79| B     | Good           |
| 0.60-0.69| C     | Fair           |
| 0.50-0.59| D     | Needs Work     |
| <0.50    | F     | Poor           |

---

## 🔧 Advanced Features

### Python API Usage

```python
from core.pipeline import process_prompt_detailed

# Process a prompt
result = process_prompt_detailed("create a sunset photo", num_variants=3)

# Access results
original = result["original"]
print(f"Original Score: {original['score']}")
print(f"Analysis: {original['analysis']}")

# Get best variant
best = result["best_variant"]
print(f"Best Variant: {best['prompt']}")
print(f"Score: {best['score']}")
```

### Batch Processing

```python
from core.pipeline import batch_process

prompts = [
    "cat photo",
    "write about AI",
    "sort function in Python"
]

results = batch_process(prompts, num_variants=3)

for i, result in enumerate(results):
    print(f"Prompt {i+1}: {result['best_variant']['score']}")
```

### Compare Two Prompts

```python
from core.pipeline import compare_prompts

comparison = compare_prompts(
    "cat photo",
    "professional photograph of a cat with detailed fur"
)

print(f"Winner: {comparison['winner']}")
print(f"Score Difference: {comparison['score_difference']}")
```

---

## 🎨 Customization

### Adding Custom Styles

Edit `data/styles.json` to add your own style presets:

```json
{
  "image_styles": {
    "my_style": {
      "descriptors": ["custom", "unique", "personalized"],
      "lighting": ["dramatic", "studio"],
      "composition": ["centered", "balanced"]
    }
  }
}
```

### Creating Templates

Add templates in `data/templates.json`:

```json
{
  "image_templates": [
    {
      "name": "my_template",
      "template": "Create a {style} image of {subject} with {details}",
      "example": "Create a cinematic image of a city with dramatic lighting"
    }
  ]
}
```

---

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=core --cov=models

# Run specific test file
pytest tests/test_pipeline.py
```

---

## 🔌 Integration with AI APIs

### OpenAI Integration

```python
import openai
from core.pipeline import process_prompt

# Refine your prompt
original_prompt = "cat photo"
results = process_prompt(original_prompt)
best_prompt = results[0][0]

# Use with OpenAI
response = openai.Image.create(
    prompt=best_prompt,
    n=1,
    size="1024x1024"
)
```

### Anthropic Claude Integration

```python
import anthropic
from core.pipeline import process_prompt

client = anthropic.Anthropic(api_key="your-api-key")

# Refine your prompt
original_prompt = "write about AI"
results = process_prompt(original_prompt)
best_prompt = results[0][0]

# Use with Claude
message = client.messages.create(
    model="claude-3-opus-20240229",
    max_tokens=1024,
    messages=[{"role": "user", "content": best_prompt}]
)
```

### Stable Diffusion / Runway ML

```python
from core.pipeline import process_prompt

# Refine your image prompt
original_prompt = "fantasy landscape"
results = process_prompt(original_prompt)
best_prompt = results[0][0]

# Use with your preferred image generation API
# stability_api.generate(prompt=best_prompt)
# runway_ml.generate(prompt=best_prompt)
```

---

## 📝 Logging and Analytics

PIE automatically logs all interactions to `data/logs/` in JSONL format:

```json
{
  "timestamp": "2024-01-15T10:30:00",
  "original_prompt": "cat photo",
  "analysis": {...},
  "refined_variants": [...]
}
```

Use these logs to:
- Analyze prompt patterns
- Train custom models
- Track improvement over time
- Build prompt libraries

---

## 🚦 Roadmap

### Current Version: 0.1.0
- ✅ Core pipeline implementation
- ✅ Multi-metric scoring
- ✅ Interactive CLI
- ✅ Basic refinement strategies

### Planned Features
- [ ] Web interface (Next.js dashboard)
- [ ] Fine-tuned ML models for scoring
- [ ] Advanced vectorization with sentence-transformers
- [ ] Direct API integrations (OpenAI, Anthropic, etc.)
- [ ] Prompt library with search
- [ ] A/B testing framework
- [ ] Multi-language support
- [ ] Browser extension
- [ ] Collaborative prompt workspace

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

```bash
# Clone the repo
git clone https://github.com/yourusername/prompt-intelligence-engine.git
cd prompt-intelligence-engine

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install development dependencies
pip install -r requirements.txt
pip install pytest pytest-cov black flake8

# Run tests
pytest tests/

# Format code
black core/ models/ tests/
```

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- Inspired by Anthropic Claude's prompt engineering principles
- Built with ❤️ for the AI community
- Thanks to all contributors and users

---

## 📧 Contact

For questions, suggestions, or feedback:
- **Issues**: [GitHub Issues](https://github.com/yourusername/prompt-intelligence-engine/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/prompt-intelligence-engine/discussions)

---

## 🌟 Star History

If you find PIE useful, please consider giving it a star on GitHub! ⭐

---

**Made with 🧠 by the PIE Team**
