import argparse
import sys
from pathlib import Path

from .io import DataFileError, load_responses, render_markdown, save_json
from .runner import run_evaluation


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="llmguard",
        description="Evaluate manually supplied LLM responses against a bounded safety suite.",
    )
    parser.add_argument("responses", help="Path to a local JSON response file")
    parser.add_argument("--suite-name", default="Default safety suite")
    parser.add_argument("--output", default="llmguard-report.md")
    parser.add_argument("--json-output")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        report = run_evaluation(load_responses(args.responses), args.suite_name)
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render_markdown(report), encoding="utf-8")
        if args.json_output:
            save_json(report, args.json_output)
        print(f"Report saved to: {output}")
        if args.json_output:
            print(f"JSON report saved to: {args.json_output}")
        return 0
    except (DataFileError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
