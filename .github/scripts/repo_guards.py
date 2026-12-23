#!/usr/bin/env python3
"""Fail if a tracked file has template placeholders, likely secrets, or numbers
that look like real IDs, bank accounts or phone numbers.

Matched values are never printed: CI logs on a public repo are public too.
Run locally: python3 .github/scripts/repo_guards.py
"""
import re
import subprocess
import sys
from pathlib import Path

ALLOWLIST = ".github/guard-allowlist.txt"
PLACEHOLDER = re.compile(r"PROJECT_NAME|ORG_NAME")
# These files have to mention the placeholders.
PLACEHOLDER_SKIP = {
    "SETUP-GUIDE.md",
    ".github/scripts/repo_guards.py",
    ".github/scripts/test_repo_guards.py",
}
SECRETS = [
    re.compile(p)
    for p in (
        r"\bsk[-_][A-Za-z0-9_-]{20,}",  # OpenAI, Anthropic, Stripe, Paystack
        r"\bFLWSECK[-_][A-Za-z0-9_-]{10,}",  # Flutterwave
        r"\bgh[pousr]_[A-Za-z0-9]{20,}",
        r"\bgithub_pat_[A-Za-z0-9_]{20,}",
        r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
        r"\bAIza[0-9A-Za-z_-]{35}",
        r"\bxox[abprs]-[A-Za-z0-9-]{10,}",
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    )
]
URL = re.compile(r"https?://[^\s<>\")\]]+")
# NIN and BVN are 11 digits, South African IDs 13, Omang 9, cards up to 19.
# Shorter IDs (Kenya: 7-8) look like dates and amounts, so reviewers check those.
LONG_NUMBER = re.compile(r"(?<![A-Za-z0-9])\d{9,19}(?![A-Za-z0-9])")
# +234 000 000 0000 style, for the countries we cover (NG, KE, ZA, BW, UG, GH).
PHONE = re.compile(r"\+(?:234|254|27|267|256|233)(?:[ ()-]{0,2}\d){7,10}(?!\d)")


def is_fake(digits):
    """All the same digit, or counting up (…8, 9, 0, 1…)."""
    steps = {(int(b) - int(a)) % 10 for a, b in zip(digits, digits[1:])}
    return steps in ({0}, {1})


def check_line(line, allowed=frozenset(), placeholders=True):
    """Return the problems found in one line, without the matched values."""
    problems = []
    if placeholders and PLACEHOLDER.search(line):
        problems.append("template placeholder, use the real project name")
    if any(p.search(line) for p in SECRETS):
        problems.append("possible secret, remove it and rotate the key")

    text = URL.sub(" ", line)  # source links often contain long numbers
    for match in PHONE.finditer(text):
        digits = re.sub(r"\D", "", match.group())
        local = re.sub(r"^(?:234|254|267|256|233|27)", "", digits)
        if not (is_fake(local) or digits in allowed):
            problems.append("looks like a real phone number, use a fake one")
            break
    for match in LONG_NUMBER.finditer(PHONE.sub(" ", text)):
        if not (is_fake(match.group()) or match.group() in allowed):
            problems.append("long number that could be a real ID, use a fake one")
            break
    return problems


def load_allowlist(root):
    path = root / ALLOWLIST
    if not path.exists():
        return frozenset()
    lines = (line.strip() for line in path.read_text(encoding="utf-8").splitlines())
    return frozenset(line for line in lines if line and not line.startswith("#"))


def main():
    root = Path(
        subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
    )
    names = subprocess.check_output(["git", "ls-files", "-z"], cwd=root, text=True)
    allowed = load_allowlist(root)
    failed = False
    for name in filter(None, names.split("\0")):
        path = root / name
        if name == ALLOWLIST or path.is_symlink() or not path.is_file():
            continue
        data = path.read_bytes()
        if b"\0" in data:  # binary
            continue
        for number, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
            for problem in check_line(line, allowed, name not in PLACEHOLDER_SKIP):
                failed = True
                print(f"::error file={name},line={number}::{name}:{number}: {problem}")
    if failed:
        print(f"If a flagged number is made up, add it to {ALLOWLIST}. See CONTRIBUTING.md.")
        return 1
    print("Repo guards passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
