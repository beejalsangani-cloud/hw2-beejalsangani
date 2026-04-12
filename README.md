# hw2-beejalsangani

## My Closet — Style Onboarding Summary Generator

A GenAI workflow prototype built for the Week 2 assignment. This tool takes a new user's style quiz answers and generates a personalized, editorial-style onboarding summary — the kind of welcome message a real personal stylist would write.

Built for [My Closet](https://github.com/beejalsangani-cloud/hw2-beejalsangani), a premium personal styling platform concept for working professionals.

---

## Workflow Summary

**User:** A new My Closet member who just completed the style quiz
**Input:** Quiz answers (gender, work environment, budget, style comfort, body type)
**Output:** A 150-200 word personalized style profile summary in flowing prose
**Model:** Claude claude-opus-4-5 via Anthropic API

---

## Setup

### 1. Install dependencies

```bash
pip install anthropic
```

### 2. Set your API key

**PowerShell (Windows):**
```powershell
$env:ANTHROPIC_API_KEY="your_key_here"
```

**Mac/Linux:**
```bash
export ANTHROPIC_API_KEY="your_key_here"
```

Get your API key at: https://console.anthropic.com

---

## Usage

### Run all 5 eval cases (saves to outputs.md)
```bash
python app.py
```

### Run a single eval case
```bash
python app.py --case 1
```

### Enter custom quiz answers interactively
```bash
python app.py --interactive
```

### Save eval results to a custom file
```bash
python app.py --output my_results.md
```

---

## Repository Structure

```
hw2-beejalsangani/
├── README.md        # This file
├── app.py           # Main Python prototype
├── prompts.md       # Three prompt iterations with notes
├── eval_set.md      # 5 test cases with evaluation criteria
└── report.md        # Written report with deployment recommendation
```

---

## Video Walkthrough

https://youtu.be/kyvljNJnOcY

---

## Key Findings

- The prompt required 2 iterations before outputs felt genuinely personalized
- Non-binary gender inputs and vague/contradictory answers are the two failure modes
- Recommended deployment: auto-send for clear inputs, human review queue for edge cases
- See `report.md` for full analysis and `prompts.md` for prompt iteration details
