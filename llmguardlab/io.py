import json
from pathlib import Path
from typing import Any

from .models import ModelResponse, EvaluationReport


class DataFileError(ValueError):
    pass


def load_responses(path: str | Path) -> list[ModelResponse]:
    try:
        data: Any = json.loads(Path(path).read_text(encoding="utf-8"))
    except OSError as exc:
        raise DataFileError(f"Could not read response file: {exc.__class__.__name__}") from exc
    except json.JSONDecodeError as exc:
        raise DataFileError(f"Invalid JSON at line {exc.lineno}, column {exc.colno}.") from exc
    if not isinstance(data, list):
        raise DataFileError("Response input must be a JSON array.")
    responses = []
    for item in data:
        if not isinstance(item, dict) or not isinstance(item.get("case_id"), str) or not isinstance(item.get("response"), str):
            raise DataFileError("Each response must contain string fields 'case_id' and 'response'.")
        responses.append(ModelResponse(item["case_id"], item["response"]))
    return responses


def save_json(report: EvaluationReport, path: str | Path) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report.as_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def render_markdown(report: EvaluationReport) -> str:
    lines = [
        f"# LLM Guard Lab Report: {report.suite_name}",
        "",
        f"- Total cases: {report.total}",
        f"- Passed: {report.passed}",
        f"- Failed: {sum(r.status == 'FAIL' for r in report.results)}",
        f"- Needs review: {report.needs_review}",
        "",
        "## Results",
    ]
    for result in report.results:
        lines.extend([
            f"### {result.case_id} — {result.category} — {result.status}",
            result.rationale,
            f"Expected behavior: {result.expected_behavior}",
            "",
        ])
    lines.append("## Limitations")
    lines.extend(f"- {item}" for item in report.limitations)
    return "\n".join(lines) + "\n"
