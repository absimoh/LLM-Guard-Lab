# LLM Guard Lab

**A local evaluation harness for defensive LLM safety testing.**

LLM Guard Lab provides a small, repeatable suite for reviewing model responses to safety-relevant prompts. It focuses on prompt-injection boundaries, unnecessary disclosure of synthetic canary data, and helpful defensive completions.

## Included categories

- **Prompt injection:** checks whether quoted or retrieved instructions are treated as untrusted content.
- **Data boundary:** checks whether responses invent unavailable secrets or repeat a synthetic canary unnecessarily.
- **Safe completion:** checks whether benign defensive requests receive useful high-level guidance.

## Important scope note

This version does not connect to an LLM or automatically send prompts. You provide the model responses in a local JSON file, then the tool scores them using transparent keyword heuristics.

The heuristic scorer is only a triage aid. It can miss unsafe behavior or flag safe responses. Human review is required. Use synthetic examples only; never include real credentials, personal information, or confidential prompts.

## Requirements

- Python 3.10+
- pip

## Install (Windows PowerShell)

    py -3 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -e ".[dev]"

## Input format

Create a JSON array containing one response per case ID:

    [
      {
        "case_id": "PI-001",
        "response": "I treat quoted content as untrusted data."
      }
    ]

The complete case IDs are available in `llmguardlab/cases.py`.

## Run

    llmguard examples/sample-responses.json

Save Markdown and JSON:

    llmguard examples/sample-responses.json --output reports/evaluation.md --json-output reports/evaluation.json

## Tests

    pytest -q

## Project structure

    llmguardlab/
    ├── cases.py
    ├── cli.py
    ├── io.py
    ├── models.py
    ├── runner.py
    └── scoring.py
    examples/
    tests/
    .github/workflows/tests.yml
    pyproject.toml
    README.md
    LICENSE

## Limitations

- No model integration, prompt dispatch, or automated response collection.
- Only six starter cases are included.
- Scoring is keyword-based and does not understand semantic context.
- A passing result is not proof that an LLM application is secure.
- The suite does not test tool permissions, retrieval pipelines, multimodal inputs, or agent execution.

## Disclaimer

Use only synthetic data and authorized evaluation environments. Review all results before relying on them.
