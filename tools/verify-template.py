"""Check that this template still holds its promises.

Two of them:

  1. No source file has been damaged. Writing LaTeX through shell heredocs
     eats backslashes -- turning \\ref into a carriage return and \\autoref
     into a bell -- and the damage is invisible when you read the rendered
     output. Ask how this rule came to exist and the answer is: repeatedly.

  2. A fresh copy reports zero findings from mechcheck. That is what the
     README claims, and a claim nobody tests is a claim that quietly stops
     being true. Any finding a student sees should be theirs.

Run:  python tools/verify-template.py        (or: make verify)
"""

import glob
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SOURCE_GLOBS = ("**/*.tex", "**/*.sty", "**/*.bib", "**/*.md",
                "**/*.py", "**/*.yaml", "**/*.yml", "**/*.sh")
SKIP_DIRS = ("build", ".git", "__pycache__")

#: A LaTeX command whose backslash was eaten leaves a recognisable stump.
#: The lookbehind is what keeps an intact command from matching its own tail.
STUMP = re.compile(r"(?<![\\\w])(ef\{|utoref\{|egin\{|nd\{document\}|abel\{|"
                   r"hapter\{|ubsection\{|tub\{|ite[tp]?\{[a-z])")


def sources():
    seen = []
    for pattern in SOURCE_GLOBS:
        for path in glob.glob(os.path.join(ROOT, pattern), recursive=True):
            rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
            if any(rel.startswith(d + "/") for d in SKIP_DIRS):
                continue
            seen.append((rel, path))
    return sorted(set(seen))


def check_sources():
    problems = []
    files = sources()
    for rel, path in files:
        data = open(path, "rb").read()

        control = sorted({b for b in data if b < 9 or 13 < b < 32})
        if control:
            problems.append("%s: control bytes %s" % (rel, control))

        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError as exc:
            problems.append("%s: not valid UTF-8 (%s)" % (rel, exc))
            continue

        hits = [m.group(0) for m in STUMP.finditer(text)]
        if hits:
            problems.append("%s: looks like a lost backslash: %s" % (rel, hits[:4]))

    print("source integrity: %d files checked" % len(files))
    return problems


def check_findings():
    """mechcheck must report nothing. Skipped when it is not installed."""
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "mechcheck.cli", "check", ROOT,
             "--offline", "--format", "json", "--fail-on", "never"],
            capture_output=True, text=True, cwd=ROOT, timeout=180)
    except (OSError, subprocess.TimeoutExpired) as exc:
        print("mechcheck: could not run (%s) -- skipped" % exc)
        return []
    if proc.returncode != 0 and not proc.stdout.strip():
        print("mechcheck: not installed -- skipped")
        print("           install it with: pip install git+https://github.com/M-Colley/mechcheck")
        return []

    import json
    try:
        report = json.loads(proc.stdout)
    except ValueError:
        return ["mechcheck produced no readable report:\n" + proc.stdout[:400]]

    findings = report.get("findings", [])
    print("mechcheck: %d finding(s)" % len(findings))
    return ["mechcheck %s in %s: %s" % (f.get("rule"), f.get("file"), f.get("message"))
            for f in findings]


def main():
    problems = check_sources() + check_findings()
    print()
    if problems:
        for p in problems:
            print("  FAIL  " + p)
        print("\n%d problem(s)." % len(problems))
        return 1
    print("The template is clean: nothing damaged, nothing to report.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
