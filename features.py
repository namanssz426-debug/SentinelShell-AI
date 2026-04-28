import re
from typing import List

SUSPICIOUS_TOKENS = [
    "curl", "wget", "base64", "chmod", "launchctl", "plist", "sudo", "nc",
    "/dev/tcp", "osascript", "python -c", "perl -e", "/tmp", "eval"
]


def extract_features(command: str) -> List[float]:
    """Convert a shell command into numeric behavior features."""
    length = len(command)
    pipes = command.count("|")
    semicolons = command.count(";")
    redirects = command.count(">") + command.count("<")
    ampersands = command.count("&")
    quotes = command.count("'") + command.count('"')
    slash_count = command.count("/")
    dash_count = command.count("-")
    suspicious_count = sum(1 for token in SUSPICIOUS_TOKENS if token.lower() in command.lower())
    entropy_like = len(set(command)) / max(length, 1)
    url_count = len(re.findall(r"https?://", command, re.IGNORECASE))
    encoded_like = 1 if re.search(r"[A-Za-z0-9+/]{30,}={0,2}", command) else 0

    return [
        length,
        pipes,
        semicolons,
        redirects,
        ampersands,
        quotes,
        slash_count,
        dash_count,
        suspicious_count,
        entropy_like,
        url_count,
        encoded_like,
    ]
