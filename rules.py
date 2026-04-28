import re
from dataclasses import dataclass
from typing import List


@dataclass
class RuleFinding:
    category: str
    severity: str
    confidence: float
    reason: str
    matched_rule: str


RULES = [
    {
        "name": "remote_fetch_execute",
        "pattern": r"(curl|wget)\s+[^|;&]+\|\s*(sh|bash|zsh|python|perl)",
        "category": "Remote Fetch & Execute",
        "severity": "HIGH",
        "confidence": 0.92,
        "reason": "Downloads remote content and executes it directly through a shell pipeline.",
    },
    {
        "name": "base64_execution",
        "pattern": r"base64\s+(-d|--decode).*(sh|bash|zsh|python|exec)",
        "category": "Encoded Payload Execution",
        "severity": "HIGH",
        "confidence": 0.88,
        "reason": "Uses Base64 decoding near an execution primitive, often seen in obfuscated payloads.",
    },
    {
        "name": "launch_agent_persistence",
        "pattern": r"(launchctl\s+(load|bootstrap)|Library/LaunchAgents|\.plist)",
        "category": "Persistence Attempt",
        "severity": "HIGH",
        "confidence": 0.86,
        "reason": "References macOS LaunchAgents or launchctl, commonly used for persistence.",
    },
    {
        "name": "chmod_tmp_execution",
        "pattern": r"chmod\s+\+x\s+(/tmp|/var/tmp|/private/tmp).*(;|&&).*(/tmp|/var/tmp|/private/tmp)",
        "category": "Suspicious Temporary Execution",
        "severity": "MEDIUM",
        "confidence": 0.78,
        "reason": "Makes a temporary file executable and then runs it.",
    },
    {
        "name": "reverse_shell_indicator",
        "pattern": r"(nc\s+-e|bash\s+-i|/dev/tcp/|python.*socket.*connect)",
        "category": "Reverse Shell Indicator",
        "severity": "CRITICAL",
        "confidence": 0.95,
        "reason": "Command contains indicators commonly associated with reverse shells.",
    },
    {
        "name": "sudo_destructive_command",
        "pattern": r"sudo\s+rm\s+-rf\s+(/|/System|/Library|~)",
        "category": "Destructive Privileged Command",
        "severity": "CRITICAL",
        "confidence": 0.96,
        "reason": "Potentially destructive privileged delete command detected.",
    },
]


def evaluate_rules(command: str) -> List[RuleFinding]:
    findings: List[RuleFinding] = []
    for rule in RULES:
        if re.search(rule["pattern"], command, re.IGNORECASE):
            findings.append(
                RuleFinding(
                    category=rule["category"],
                    severity=rule["severity"],
                    confidence=rule["confidence"],
                    reason=rule["reason"],
                    matched_rule=rule["name"],
                )
            )
    return findings
