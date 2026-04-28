from dataclasses import dataclass
from typing import List

import numpy as np
from sklearn.ensemble import IsolationForest

from .features import extract_features
from .rules import evaluate_rules


@dataclass
class DetectionResult:
    command: str
    severity: str
    confidence: float
    category: str
    reason: str
    anomaly_score: float


class SentinelShellDetector:
    def __init__(self) -> None:
        self.model = IsolationForest(contamination=0.18, random_state=42)
        self.is_trained = False

    def train_baseline(self, commands: List[str]) -> None:
        if len(commands) < 3:
            commands = commands + [
                "ls -la",
                "git status",
                "python3 app.py",
                "pip install requests",
                "cd ~/Desktop",
            ]
        matrix = np.array([extract_features(cmd) for cmd in commands])
        self.model.fit(matrix)
        self.is_trained = True

    def scan(self, commands: List[str]) -> List[DetectionResult]:
        if not self.is_trained:
            self.train_baseline(commands)

        results: List[DetectionResult] = []
        feature_matrix = np.array([extract_features(cmd) for cmd in commands])
        anomaly_predictions = self.model.predict(feature_matrix)
        anomaly_scores = self.model.decision_function(feature_matrix)

        for command, prediction, score in zip(commands, anomaly_predictions, anomaly_scores):
            rule_findings = evaluate_rules(command)

            for finding in rule_findings:
                results.append(
                    DetectionResult(
                        command=command,
                        severity=finding.severity,
                        confidence=finding.confidence,
                        category=finding.category,
                        reason=finding.reason,
                        anomaly_score=float(score),
                    )
                )

            if prediction == -1 and not rule_findings:
                results.append(
                    DetectionResult(
                        command=command,
                        severity="MEDIUM",
                        confidence=0.68,
                        category="Behavioral Anomaly",
                        reason="Command behavior is statistically unusual compared with the baseline.",
                        anomaly_score=float(score),
                    )
                )

        return results
