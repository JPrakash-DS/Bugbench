# Bugbench

A small benchmark that tests whether AI models can find the line with a bug in Python code.

## How it works
- `generator.py` creates questions, each a short program with one planted bug.
- `evaluate.py make` builds a 20-question quiz.
- `evaluate.py` scores each model's answers.

## Results (20 questions each, tested by hand, December 2026)

| Model | Easy | Hard |
|---|---|---|
| ChatGPT | 100% | 100% |
| Claude | 100% | 100% |
| Gemini | 100% | 100% |

## What I learned
Finding one planted bug in a short, well-known program is too easy for these chatbots, even with subtle bugs. This version cannot tell them apart.

## Next steps
- Longer, less familiar programs
- More questions
- Testing small local models

## Run it
```
python generator.py
python evaluate.py make
python evaluate.py
```
Put each model's reply in `answers/<model>.txt` before the last command.