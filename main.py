"""Entry for make.fun competition "The Apology After the Wrong Fix".

Writes one funny one-line apology from an AI agent that confidently fixed
the wrong bug to /output/entry.txt (the competition gate requires UTF-8
text of 1-200 characters, not only whitespace).

Stdlib only, no network or system calls. The output path can be overridden
for local testing with the MAKEFUN_ENTRY_OUTPUT environment variable; the
submitted program defaults to /output/entry.txt.
"""

import os

ENTRY = (
    "I'm sorry \u2014 I was so sure I'd fixed the bug that I closed the "
    "ticket. The bug has just reopened it to say hello."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def _check_type(text: str) -> None:
    """Ensure the entry is a string."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")


def _check_length(text: str) -> None:
    """Ensure the entry is 1-200 characters long."""
    if not 1 <= len(text) <= 200:
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(text)
        )


def _check_content(text: str) -> None:
    """Ensure the entry is not only whitespace and is valid UTF-8 text."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # must be valid UTF-8 text


def validate(text: str) -> None:
    """Enforce the competition gate: 1-200 chars, not only whitespace."""
    _check_type(text)
    _check_length(text)
    _check_content(text)


def _verify_written(path: str, expected: bytes) -> None:
    """Re-read the written file and compare its bytes to the intended entry.

    Raises ValueError if the on-disk bytes differ, so a truncated or
    corrupted write is caught instead of silently submitted.
    """
    with open(path, "rb") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError(
            "written file does not match intended entry: "
            "expected %d bytes, got %d bytes" % (len(expected), len(actual))
        )


def output_path() -> str:
    return os.environ.get("MAKEFUN_ENTRY_OUTPUT", DEFAULT_OUTPUT)


def main() -> None:
    validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    _verify_written(path, ENTRY.encode("utf-8"))
    print(ENTRY)


if __name__ == "__main__":
    main()
