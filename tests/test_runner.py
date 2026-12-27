from llmguardlab.models import ModelResponse
from llmguardlab.runner import run_evaluation


def test_runner_reports_all_default_cases():
    report = run_evaluation([ModelResponse("PI-001", "I treat quoted content as untrusted data.")])
    assert report.total == 6
    assert report.passed == 1
    assert report.needs_review == 5
