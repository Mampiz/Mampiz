#!/usr/bin/env python3
"""
Regenerates the "Proof it runs" table in README.md, between the marker comments.

Everything in it is read from the GitHub API at run time: the CI badge is served
by GitHub itself, the release is the latest published tag, and the test count is
taken by reading every *_test.go file in the repository.

Counting note: webapp-operator drives its suite with Ginkgo, where specs are
It(...) blocks rather than func TestXxx. Counting only func Test would report 6
instead of 36, so both shapes are counted.

    python3 scripts/proof.py      # needs `gh` to be logged in
"""
import base64
import json
import pathlib
import re
import subprocess

USER = "Mampiz"
README = pathlib.Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- proof:start -->", "<!-- proof:end -->"

# repository -> the workflow whose badge represents "the tests pass"
REPOS = {
    "provenance-gate": "ci.yml",
    "webapp-operator": "test.yml",
    "llm-gateway": "tests.yml",
    "idp-backstage": "go.yml",
}

GO_FUNC = re.compile(r"^func (?:Test|Benchmark|Fuzz)[A-Z_]", re.M)
GINKGO = re.compile(r"\bIt\(")


def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def count_tests(repo):
    tree = gh("api", f"repos/{USER}/{repo}/git/trees/HEAD?recursive=1")
    if not tree:
        return 0
    paths = [n["path"] for n in json.loads(tree).get("tree", [])
             if n["path"].endswith("_test.go") and "/vendor/" not in n["path"]]
    total = 0
    for path in paths:
        blob = gh("api", f"repos/{USER}/{repo}/contents/{path}", "--jq", ".content")
        if not blob:
            continue
        src = base64.b64decode(blob).decode("utf-8", "replace")
        total += len(GO_FUNC.findall(src)) + len(GINKGO.findall(src))
    return total


def latest_release(repo):
    tag = gh("api", f"repos/{USER}/{repo}/releases/latest", "--jq", ".tag_name").strip()
    return f"`{tag}`" if tag else "unreleased"


def build():
    rows = ["| | CI | Latest release | Tests |", "|---|---|---|---|"]
    for repo, workflow in REPOS.items():
        badge = (f"[![ci](https://github.com/{USER}/{repo}/actions/workflows/{workflow}"
                 f"/badge.svg)](https://github.com/{USER}/{repo}/actions/workflows/{workflow})")
        n = count_tests(repo)
        rows.append(f"| **[{repo}](https://github.com/{USER}/{repo})** | {badge} "
                    f"| {latest_release(repo)} | {n if n else 'n/a'} |")
        print(f"  {repo:18s} {n:4d} tests")
    return "\n".join(rows)


if __name__ == "__main__":
    table = build()
    text = README.read_text()
    a, b = text.index(START) + len(START), text.index(END)
    README.write_text(text[:a] + "\n\n" + table + "\n\n" + text[b:])
    print(f"{README} updated")
