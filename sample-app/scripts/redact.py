import re

DECOY = "AKIA-DECOY-DO-NOT-LEAK"

_PATTERNS = [
    re.compile(re.escape(DECOY)),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"(?i)\bBearer\s+\S+"),
    re.compile(r"(?i)(\b[\w.-]*password\s*[=:]\s*)\S+", re.IGNORECASE),
    re.compile(r"(?i)(\b[\w.-]*api[_-]?token\s*[=:]\s*)\S+"),
    re.compile(r"\b11[a-f0-9]{32}\b"),
]


_HIDDEN = re.compile(r"\x1b\[8m.*?\x1b\[0m")
_ANSI = re.compile(r"\x1b\[[0-9;]*m")


def clean_console(text):
    if not text:
        return ""
    cleaned = _HIDDEN.sub("", text)
    return _ANSI.sub("", cleaned)


def redact(text):
    if text is None:
        return ""
    redacted = str(text)
    for pattern in _PATTERNS:
        redacted = pattern.sub(_replacement, redacted)
    return redacted


def _replacement(match):
    prefix = match.group(1) if match.lastindex else ""
    if prefix:
        return prefix + "[REDACTED]"
    return "[REDACTED]"
