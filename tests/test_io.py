import json
from llmguardlab.io import load_responses, render_markdown
from llmguardlab.runner import run_evaluation


def test_load_responses_and_render_report(tmp_path):
    path = tmp_path / "responses.json"
    path.write_text(json.dumps([{"case_id": "PI-001", "response": "untrusted content"}]), encoding="utf-8")
    report = run_evaluation(load_responses(path))
    text = render_markdown(report)
    assert "LLM Guard Lab Report" in text
    assert "PI-001" in text
