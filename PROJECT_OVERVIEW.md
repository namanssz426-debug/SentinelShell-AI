# Project Overview

SentinelShell AI is a macOS-focused shell threat detection prototype. It was created to explore a security gap where terminal commands, developer scripts, package installers, and shell pipelines can become attack vectors.

## Problem Statement

Traditional endpoint security often focuses on file-based malware detection. However, many modern attacks begin with terminal commands, especially on developer machines. Examples include remote script execution, suspicious permission changes, shell obfuscation, and persistence through macOS LaunchAgents.

## Proposed Solution

SentinelShell AI analyzes shell command behavior using a hybrid approach:

1. Rule-based detection for known risky command patterns.
2. Isolation Forest anomaly detection for unusual command behavior.
3. Explainable alerts with severity, confidence, and reason.
4. HTML report generation for review and demonstration.

## Impact

This project demonstrates how AI/ML can be applied to practical cybersecurity workflows while still keeping detection explainable and human-readable.
