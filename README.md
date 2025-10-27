# simple-pipeline

A minimal Python project to demonstrate a basic Jenkins pipeline (Checkout → Build → Test → Deploy).

## Files
- `app.py` - simple Python function `greet(name)` and runnable main.
- `test_app.py` - pytest tests for the function.
- `requirements.txt` - lists `pytest`.
- `Jenkinsfile` - Declarative Jenkins pipeline with stages: Checkout, Build, Test, Deploy.

## How to run locally (without Jenkins)
1. Create virtual environment:
   ```bash
   python3 -m venv .venv
   . .venv/bin/activate
