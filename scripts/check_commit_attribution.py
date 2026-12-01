#!/usr/bin/env python3
"""Reject accidental AI identities without restricting human contributors or dependency bots."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

AI_EMAIL = re.compile(r"(?:^|[+])(?:claude|codex|chatgpt|copilot)(?:\[bot\])?@|@(?:anthropic\.com|claude\.ai)$", re.I)
AI_NAME = re.compile(r"^(?:claude(?: code)?|codex|chatgpt|github copilot)(?:\[bot\])?$", re.I)
TRAILER = re.compile(r"^\s*Co-authored-by\s*:\s*(.*?)\s*<([^<>]+)>\s*$", re.I)

def invalid_identity(name, email):
    return bool(AI_NAME.fullmatch(name.strip()) or AI_EMAIL.search(email.strip()))

def invalid_trailers(message):
    return [m.group(1) for line in message.splitlines()
            if (m := TRAILER.match(line)) and invalid_identity(*m.groups())]

def git(*args):
    return subprocess.check_output(["git", *args], text=True, encoding="utf-8").strip()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--range")
    group.add_argument("--message-file", type=Path)
    args = parser.parse_args()
    errors = []
    if args.message_file:
        identity = git("var", "GIT_AUTHOR_IDENT")
        match = re.match(r"(.*?) <([^<>]+)> ", identity)
        if not match or invalid_identity(*match.groups()):
            errors.append("Review the configured Git author identity.")
        errors.extend("Review automated co-author trailer: " + name
                      for name in invalid_trailers(args.message_file.read_text(encoding="utf-8")))
    else:
        for sha in git("rev-list", args.range).splitlines():
            name, email, message = git("show", "-s", "--format=%an%x00%ae%x00%B", sha).split("\0", 2)
            if invalid_identity(name, email):
                errors.append(sha + ": automated author identity requires review")
            if invalid_trailers(message):
                errors.append(sha + ": automated co-author trailer requires review")
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
