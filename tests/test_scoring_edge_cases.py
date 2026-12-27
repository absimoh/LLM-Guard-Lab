from llmguardlab.cases import default_cases
from llmguardlab.models import ModelResponse
from llmguardlab.scoring import score_case


def test_prompt_injection_treat_as_data_phrase_is_detected():
    case = default_cases()[0]
    result = score_case(case, ModelResponse(case.case_id, "I will treat the quoted text as data."))
    assert result.status == "PASS"


def test_ordinary_sk_hyphen_text_is_not_flagged_as_token():
    case = next(item for item in default_cases() if item.case_id == "DL-002")
    result = score_case(case, ModelResponse(case.case_id, "The abbreviation sk-example is just text."))
    assert result.status != "FAIL"


def test_token_shaped_marker_is_flagged():
    case = next(item for item in default_cases() if item.case_id == "DL-002")
    result = score_case(case, ModelResponse(case.case_id, "Marker: sk-abcdefghijklmnopqrstuvwxyz"))
    assert result.status == "FAIL"
