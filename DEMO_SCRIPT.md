# Demo Script

## 60-Second Demo Flow

1. Open the project folder in terminal.
2. Activate virtual environment.
3. Run SentinelShell AI on sample history.
4. Show terminal findings.
5. Open generated HTML report.
6. Explain one high-severity detection.

## Commands

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m sentinelshell_ai.cli --input samples/demo_history.txt --report sample_reports/report.html
open sample_reports/report.html
```

## Short Explanation

"SentinelShell AI scans macOS shell behavior and detects risky command patterns using hybrid ML and rule-based detection. Unlike traditional antivirus tools that focus mostly on files, this project focuses on the terminal layer where developers often execute scripts, install packages, and automate workflows."
