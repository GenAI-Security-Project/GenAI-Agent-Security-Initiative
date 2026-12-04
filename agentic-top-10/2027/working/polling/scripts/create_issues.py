#!/usr/bin/env python3
"""
OWASP Top 10 for Agentic Applications 2027: community review.
Bulk-create the feedback issues: one per published 2026 entry (Track A).

Repo: GenAI-Security-Project/GenAI-Agent-Security-Initiative

WHAT THIS DOES
  1. Ensures the labels listed in issues.json exist in the repo (idempotent:
     creates missing labels, updates color and description on existing ones).
  2. Creates one feedback issue per entry in issues.json, posting each title,
     body and label list exactly as written there.

  issues.json is the only input. Its bodies are already rendered, the ballot
  URL included. This script does no templating.

USAGE
  # Preview every issue (no token needed, nothing is posted)
  python3 create_issues.py --form-url "https://docs.google.com/forms/d/e/<id>/viewform" --dry-run

  # Create the issues
  GH_TOKEN="$(gh auth token)" python3 create_issues.py --form-url "https://docs.google.com/forms/d/e/<id>/viewform"

  --form-url must equal _meta.form_url in issues.json. It is a check that the
  bodies carry the live ballot URL, not an input.

  --issues-file reads another issues.json (default: the one next to this file).

  Issues post sequentially with a short pause to stay under GitHub's
  secondary rate limits. The script is idempotent on labels, not on issues:
  re-running creates duplicates.

EXIT CODES
  0  success
  1  configuration error (missing token, form URL mismatch, missing file)
  2  GitHub API error

DEPENDENCIES
  Python 3.9+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

REPO = "GenAI-Security-Project/GenAI-Agent-Security-Initiative"
API_BASE = "https://api.github.com"
RATE_PAUSE_SEC = 1.0  # between issue creates
TIMEOUT_SEC = 30
ISSUES_PATH = Path(__file__).resolve().parent / "issues.json"

# ---------- HTTP ----------


def _request(method: str, path: str, token: str, body: dict | None = None) -> tuple[int, Any]:
    url = f"{API_BASE}{path}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "owasp-agentic-top10-2027-issue-creator/1.0")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_SEC) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8") or "null")
    except urllib.error.HTTPError as e:
        try:
            err_body = json.loads(e.read().decode("utf-8") or "null")
        except Exception:
            err_body = {"message": str(e)}
        return e.code, err_body

# ---------- Labels ----------


def ensure_labels(labels: list[dict], token: str, dry_run: bool) -> None:
    print(f"[labels] ensuring {len(labels)} labels in {REPO}")
    for label in labels:
        name, color, desc = label["name"], label["color"], label["description"]
        if dry_run:
            print(f"  [dry-run] would upsert label {name!r} color={color}")
            continue
        status, body = _request("POST", f"/repos/{REPO}/labels", token, {
            "name": name, "color": color, "description": desc,
        })
        if status == 201:
            print(f"  + created label {name}")
        elif status == 422:  # already exists
            status_p, _ = _request(
                "PATCH",
                f"/repos/{REPO}/labels/{urllib.parse.quote(name)}",
                token,
                {"new_name": name, "color": color, "description": desc},
            )
            if status_p == 200:
                print(f"  ~ updated existing label {name}")
            else:
                print(f"  ! could not update label {name} (status {status_p})")
        else:
            print(f"  ! error creating label {name}: status {status} body {body}")
            sys.exit(2)

# ---------- Issues ----------


def post_issue(entry: dict, token: str, dry_run: bool) -> int | None:
    title, body, labels = entry["title"], entry["body"], entry["labels"]
    if dry_run:
        print(f"  [dry-run] would create issue: {title}")
        print(f"             labels: {labels}")
        print("----- body -----")
        print(body)
        print("----- end -----")
        return None
    status, response = _request("POST", f"/repos/{REPO}/issues", token, {
        "title": title, "body": body, "labels": labels,
    })
    if status == 201:
        print(f"  + #{response.get('number')} {title}")
        print(f"     {response.get('html_url')}")
        return response.get("number")
    print(f"  ! failed to create {title!r}: status {status} body {response}")
    sys.exit(2)

# ---------- Main ----------


def main() -> int:
    parser = argparse.ArgumentParser(description="Create the community review feedback issues.")
    parser.add_argument("--form-url", required=True,
                        help="Published URL of the ballot; must equal _meta.form_url in issues.json")
    parser.add_argument("--dry-run", action="store_true", help="Print every issue; post nothing.")
    parser.add_argument("--issues-file", default=str(ISSUES_PATH), help="Path to issues.json")
    args = parser.parse_args()

    issues_file = Path(args.issues_file)
    if not issues_file.exists():
        print("ERROR: issues file not found", file=sys.stderr)
        return 1
    config = json.loads(issues_file.read_text(encoding="utf-8"))
    meta = config["_meta"]
    if meta.get("repo") != REPO:
        print("ERROR: issues.json names another repository", file=sys.stderr)
        return 1
    if args.form_url != meta.get("form_url"):
        print("ERROR: --form-url does not equal _meta.form_url in issues.json", file=sys.stderr)
        return 1

    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token and not args.dry_run:
        print("ERROR: set GH_TOKEN or GITHUB_TOKEN before running.", file=sys.stderr)
        return 1

    track_a = config["track_a"]
    print(f"OWASP Top 10 for Agentic Applications 2027 issue creator (dry_run={args.dry_run})")
    print(f"  repo:     {REPO}")
    print(f"  form url: {args.form_url}")
    print(f"  track A:  {len(track_a)} issues")

    ensure_labels(meta["labels"], token or "", args.dry_run)
    for name, entries in (("track-a", track_a),):
        print(f"[{name}] creating issues")
        for entry in entries:
            post_issue(entry, token or "", args.dry_run)
            if not args.dry_run:
                time.sleep(RATE_PAUSE_SEC)

    print("done.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
