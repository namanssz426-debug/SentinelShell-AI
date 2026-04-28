import argparse
from pathlib import Path

from .detector import SentinelShellDetector
from .report import generate_html_report


def read_commands(path: str):
    return [line.strip() for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(description="SentinelShell AI command history scanner")
    parser.add_argument("--input", required=True, help="Path to shell history/demo command file")
    parser.add_argument("--report", default="sample_reports/report.html", help="Output HTML report path")
    args = parser.parse_args()

    commands = read_commands(args.input)
    detector = SentinelShellDetector()
    results = detector.scan(commands)

    print("\nSentinelShell AI Scan Results")
    print("=" * 36)
    print(f"Commands scanned: {len(commands)}")
    print(f"Findings: {len(results)}\n")

    for result in results:
        print(f"[{result.severity}] {result.category}")
        print(f"Command: {result.command}")
        print(f"Reason : {result.reason}")
        print(f"Confidence: {result.confidence:.2f}\n")

    generate_html_report(results, args.report)
    print(f"HTML report saved to: {args.report}")


if __name__ == "__main__":
    main()
