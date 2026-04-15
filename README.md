# Self Improving Agent

A local self-improving coding agent built with Python and Ollama.

## Features
- Generates Python solutions for coding tasks
- Runs pytest automatically
- Reflects on failures and retries
- Stores session state in SQLite
- Stores success and failure history
- Works fully locally with Ollama

## Project Structure
- `agent/` core agent components
- `memory/` safety and memory modules
- `sandbox/` isolated execution runner
- `persistence/` SQLite session state
- `reporting/` console logger
- `cli/` command-line interface
- `tasks/` demo coding tasks
- `tests/` unit and integration tests

## Setup
```bash
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
ollama serve
