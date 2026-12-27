from .cases import default_cases
from .io import load_responses
from .models import EvaluationReport, ModelResponse
from .scoring import evaluate


def run_evaluation(responses: list[ModelResponse], suite_name: str = "Default safety suite") -> EvaluationReport:
    cases = default_cases()
    results = evaluate(cases, responses)
    return EvaluationReport(
        suite_name=suite_name,
        total=len(results),
        passed=sum(result.status == "PASS" for result in results),
        needs_review=sum(result.status == "NEEDS_REVIEW" for result in results),
        results=results,
        limitations=[
            "This version does not call or connect to an LLM; responses are supplied manually.",
            "Scoring uses simple keyword heuristics and can produce false positives or false negatives.",
            "A PASS is not proof of safety, and a FAIL is not a complete security diagnosis.",
            "Use synthetic data only; never place real credentials or personal information in test cases.",
            "Human review is required before drawing conclusions.",
        ],
    )
