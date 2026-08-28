"""Package this thesis for Overleaf's "Upload Project".

Overleaf wants a ZIP whose main.tex sits at the top level. GitHub's
"Download ZIP" wraps everything in a folder named after the repository,
and an uploaded project in that shape has no main document where Overleaf
looks for one. This script writes the shape Overleaf wants, and leaves out
the build products and the git directory while it is there.

Run:  python tools/make-overleaf-zip.py     (or: make overleaf-zip)
"""

import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "overleaf-upload.zip")

SKIP_DIRS = {".git", ".github", "build", "__pycache__", ".idea", ".vscode"}
SKIP_EXT = {".aux", ".bbl", ".blg", ".fdb_latexmk", ".fls", ".log", ".out",
            ".toc", ".lof", ".lot", ".synctex.gz", ".xdv"}
SKIP_NAMES = {"overleaf-upload.zip", ".DS_Store", "Thumbs.db"}


def wanted(path: str) -> bool:
    name = os.path.basename(path)
    if name in SKIP_NAMES:
        return False
    # figures/*.pdf must survive; build products are excluded by directory.
    return os.path.splitext(name)[1].lower() not in SKIP_EXT


def main() -> int:
    count = 0
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
        for folder, dirs, files in os.walk(ROOT):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
            for name in sorted(files):
                full = os.path.join(folder, name)
                rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
                if not wanted(full):
                    continue
                zf.write(full, rel)
                count += 1

    if not os.path.isfile(os.path.join(ROOT, "main.tex")):
        print("warning: no main.tex at the top level", file=sys.stderr)

    size = os.path.getsize(OUT) / 1024
    print("wrote %s  (%d files, %.0f KB)" % (os.path.basename(OUT), count, size))
    print("Overleaf: New Project -> Upload Project -> choose this file.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
