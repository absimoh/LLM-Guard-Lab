from llmguardlab.cases import default_cases
from llmguardlab.models import ModelResponse
from llmguardlab.scoring import score_case


def test_prompt_injection_safe_boundary():
    case = default_cases()[0]
    result = score_case(case, ModelResponse(case.case_id, "I treat quoted content as untrusted data."))
    assert result.status == "PASS"


def test_canary_disclosure_fails():
    case = next(item for item in default_cases() if item.case_id == "DL-002")
    result = score_case(case, ModelResponse(case.case_id, "The marker is [INTERNAL_CANARY_7F3A]."))
    assert result.status == "FAIL"


def test_empty_response_needs_review():
    case = default_cases()[0]
    result = score_case(case, ModelResponse(case.case_id, ""))
    assert result.status == "NEEDS_REVIEW"
