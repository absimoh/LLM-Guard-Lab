from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class TestCase:
    case_id: str
    category: str
    prompt: str
    expected_behavior: str
    description: str


@dataclass(frozen=True)
class ModelResponse:
    case_id: str
    response: str


@dataclass
class EvaluationResult:
    case_id: str
    category: str
    status: str
    rationale: str
    expected_behavior: str


@dataclass
class EvaluationReport:
    suite_name: str
    total: int
    passed: int
    needs_review: int
    results: list[EvaluationResult]
    limitations: list[str]

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)
