#!/usr/bin/env python3
"""Preserve the hand-written changelog and add missing merged-PR entries."""
import argparse
import datetime as dt
import json
import os
import re
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from repo_guards import URL, check_line

WAT = dt.timezone(dt.timedelta(hours=1))
DATE_HEADING = re.compile(r"^## (\d{4}-\d{2}-\d{2})[ \t]*$", re.M)
REPO_PATTERN = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
BOT_BRANCH = "automation/changelog"


def api_json(repo, endpoint, query=None, token=None):
    """Use only GitHub's API. Never print credentials or response bodies."""
    if not REPO_PATTERN.fullmatch(repo):
        raise ValueError("Invalid GitHub repository name")
    url = f"https://api.github.com/repos/{repo}/{endpoint}"
    if query:
        url += "?" + urlencode(query)
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "okavango-changelog",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def merged_prs(repo, token):
    """Read all closed PRs targeting main; retain only actual merges."""
    page = 1
    while True:
        batch = api_json(repo, "pulls", {
            "state": "closed", "base": "main", "sort": "created",
            "direction": "desc", "per_page": 100, "page": page,
        }, token)
        if not isinstance(batch, list):
            raise ValueError("Unexpected pull request listing")
        for pr in batch:
            if pr.get("merged_at"):
                yield pr
        if len(batch) < 100:
            return
        page += 1


def recorded_numbers(text, repo):
    """Only links into this repository identify already recorded PRs."""
    return {
        int(match)
        for match in re.findall(
            rf"https://github\.com/{re.escape(repo)}/pull/(\d+)\b",
            text,
            flags=re.I,
        )
    }


def safe_title(title):
    """Treat PR titles as untrusted data, not Markdown or instructions."""
    title = " ".join(str(title).split())
    title = "".join(c for c in title if unicodedata.category(c) != "Cf")
    if not title or check_line(title):
        return "Merged change (title omitted pending review)"
    # Do not carry arbitrary URLs or linked mentions into the changelog.
    title = URL.sub("[link omitted]", title)
    title = title.replace("@", "＠")
    title = title[:200].strip()
    title = title.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return re.sub(r"([\\`*_\[\]()|])", r"\\\1", title)


def entry(pr, repo):
    author = (pr.get("user") or {}).get("login", "unknown")
    if (not re.fullmatch(r"[A-Za-z0-9-]{1,50}(?:\[bot\])?", author)
            or check_line(author)):
        author = "unknown"
    author = author.replace("[", r"\[").replace("]", r"\]")
    number = int(pr["number"])
    title = safe_title(pr.get("title", ""))
    return f"- {title} [#{number}](https://github.com/{repo}/pull/{number}) ({author})."


def update(text, prs, repo, only_changelog):
    """Merge new entries into WAT date sections without changing old entries."""
    seen = recorded_numbers(text, repo)
    by_date = defaultdict(list)
    for pr in sorted(prs, key=lambda p: p["merged_at"], reverse=True):
        number = int(pr["number"])
        if number in seen:
            continue
        seen.add(number)
        if (pr.get("head") or {}).get("ref") == BOT_BRANCH:
            continue
        if only_changelog(number):
            continue
        date = dt.datetime.fromisoformat(
            pr["merged_at"].replace("Z", "+00:00")
        ).astimezone(WAT).date().isoformat()
        by_date[date].append(entry(pr, repo))

    if not by_date:
        return text, 0

    matches = list(DATE_HEADING.finditer(text))
    if not matches:
        raise ValueError("Expected existing date sections; changelog unchanged")
    prefix = text[:matches[0].start()].rstrip()
    sections = {}
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        date = match.group(1)
        if date in sections:
            raise ValueError("Duplicate date section; changelog unchanged")
        sections[date] = text[match.start():end].rstrip()

    for date, lines in by_date.items():
        section = sections.get(date, f"## {date}")
        heading = f"### {date} — Merged pull requests"
        heading_pattern = re.compile(rf"^{re.escape(heading)}[ \t]*$", re.M)
        found = list(heading_pattern.finditer(section))
        if len(found) > 1:
            raise ValueError("Duplicate generated heading; changelog unchanged")
        additions = "\n".join(lines)
        if found:
            end = found[0].end()
            suffix = section[end:].lstrip("\n")
            section = section[:end] + "\n\n" + additions + (
                "\n" + suffix if suffix.startswith("- ") else "\n\n" + suffix
                if suffix else ""
            )
        else:
            section += "\n\n" + heading + "\n\n" + additions
        sections[date] = section.rstrip()

    return (
        prefix + "\n\n" + "\n\n".join(
            sections[date] for date in sorted(sections, reverse=True)
        ) + "\n",
        sum(map(len, by_date.values())),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--input", type=Path, default=Path("CHANGELOG.md"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    token = os.environ.get("GH_TOKEN")

    def only_changelog(number):
        # Two rows suffice to distinguish a one-file changelog PR from
        # a multi-file contribution. Empty/unexpected responses are errors.
        files = api_json(args.repo, f"pulls/{number}/files", {
            "per_page": 2,
        }, token)
        if not isinstance(files, list) or not files:
            raise ValueError("Unexpected pull request file listing")
        return len(files) == 1 and files[0]["filename"] == "CHANGELOG.md"

    original = args.input.read_text(encoding="utf-8")
    updated, count = update(
        original, merged_prs(args.repo, token), args.repo, only_changelog
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(updated, encoding="utf-8")
    print(f"Changelog entries added: {count}")


if __name__ == "__main__":
    main()
