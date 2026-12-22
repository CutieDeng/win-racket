"""Decides whether the tip of v9.3-dev of CutieDeng/racket needs a run of
racket-ci.yml, and starts it. Used by .github/workflows/racket-ci-watch.yml.

A commit message in that repository is one datum:

  (TYPE "title" (META ...) "body")

SKIP-CI among the META symbols, as in (SKIP-CI) or (MERGE SKIP-CI), says that
the commit needs no tests. Starting at the tip, commits with SKIP-CI are passed
over, along first parents. If the commit that is reached has a run, nothing is
started; otherwise the tip is tested. So a commit with SKIP-CI doesn't hide an
untested commit below it. A merged branch is covered by its merge commit.
"""
import json, os, re, subprocess, sys

SOURCE = "CutieDeng/racket"
BRANCH = "v9.3-dev"
LIMIT = 50  # commits to pass over before testing anyway

def meta(message):
    """The META symbols, in upper case; empty if the message isn't such a datum."""
    m = re.match(r'\s*\(\s*[^\s()"]+\s+"(?:[^"\\]|\\.)*"\s*\(([^()"]*)\)', message)
    return m.group(1).upper().split() if m else []

def decide(tip, commit, tested):
    """`commit` maps an id to (message, first parent or None). The result is
    (whether to start, reason)."""
    at, passed = tip, 0
    while at and passed < LIMIT:
        if at in tested:
            return False, f"{at[:10]} has a run" + (f", and SKIP-CI is in the {passed} above it" if passed else "")
        message, parent = commit(at)
        if "SKIP-CI" not in meta(message):
            return True, f"{at[:10]} has no run" + (f"; SKIP-CI is only in the {passed} above it" if passed else "")
        at, passed = parent, passed + 1
    return True, f"no commit with a run in the last {passed}"

def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, timeout=60).stdout

def source_commit(ref):
    c = json.loads(gh("api", f"repos/{SOURCE}/commits/{ref}"))
    return c["sha"], c["commit"]["message"], (c["parents"][0]["sha"] if c["parents"] else None)

def main():
    here = os.environ["GITHUB_REPOSITORY"]
    tip = source_commit(f"heads/{BRANCH}")[0]
    runs = json.loads(gh("api", f"repos/{here}/actions/workflows/racket-ci.yml/runs?per_page=100"))["workflow_runs"]
    tested = {r["display_title"].removeprefix("racket ") for r in runs}
    start, reason = decide(tip, lambda c: source_commit(c)[1:], tested)
    if start:
        gh("workflow", "run", "racket-ci.yml", "--repo", here, "--ref", "main", "-f", f"ref={tip}")
    print(f"::notice title={'started' if start else 'not started'}::racket {tip}: {reason}")

if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as e:
        sys.exit(f"{e.cmd[:3]} failed: {e.stderr}")
