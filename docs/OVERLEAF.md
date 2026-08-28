# Writing this thesis in Overleaf

Most people write in Overleaf, so this template is built to work there
first. Everything below assumes a free account.

## Getting it in

```bash
make overleaf-zip
```

Then in Overleaf: **New Project → Upload Project** and choose
`overleaf-upload.zip`.

Do not upload GitHub's own *Download ZIP*. That one wraps every file in a
folder named after the repository, and Overleaf then finds no main document
where it looks for one. The command above writes the shape Overleaf wants
and leaves out the build products.

Once it is up:

- **Menu → Compiler:** pdfLaTeX.
- **Menu → Main document:** `main.tex`, if Overleaf did not pick it.
- **Menu → TeX Live version:** the newest offered.

Press Recompile. You should get about twenty pages, ending with a one-line
report from mechcheck.

## The checks, in Overleaf

### While it compiles, with no setup at all

`mechcheck.sty` is already in the project and already loaded. Every
recompile checks the things that can only be seen from inside LaTeX --
floats without captions, labels before captions, references to labels that
do not exist -- and prints the result as the last page of the PDF.

That page disappears when you comment out `\def\thesisdraftmode{}` for the
final version.

This costs nothing and needs nothing. If you do only one thing from this
document, this is the one, and it is already done.

### The full check, in the browser

The compile-time layer cannot see everything. Abbreviations, prose
mechanics, bibliography hygiene and whether your references actually exist
need the whole project at once.

Two ways, neither of which installs anything on your machine:

1. **Menu → Download → Source** to get a ZIP, then drop it on
   [mechcheck's single-file page](https://github.com/M-Colley/mechcheck).
   It runs entirely in your browser; the project never leaves your computer,
   except for the DOIs sent to Crossref if you ask for reference checking.
2. **The Chrome extension**, which puts a button inside the Overleaf editor
   and does the download step for you. Setup is in mechcheck's
   [chrome-extension.md](https://github.com/M-Colley/mechcheck/blob/main/docs/chrome-extension.md).

Once a week is enough while drafting. Daily in the last fortnight.

## Why the checks do not run automatically here

Overleaf's git and GitHub integrations are paid features, and even with
them the sync is manual: Overleaf does not notify anything when you type.
There is no webhook to hang continuous integration on.

That is the whole reason this template ships the checks in three separate
places instead of one. The `.github/workflows/thesis.yml` job is real and
useful if you keep a git copy, but it cannot be what a student in Overleaf
relies on, so nothing here depends on it.

## Working with a supervisor

Two habits that cost nothing and save a lot:

**Share the project read-only rather than sending PDFs.** Overleaf's share
link means your supervisor always sees the current version, and the comment
feature keeps feedback attached to the paragraph it is about.

**Recompile before you ask for feedback.** A PDF that is three passes out
of date has wrong cross-references and a wrong table of contents, and the
first thing your supervisor will do is point at them.

## If you keep a git copy as well

Useful for backups and for the CI job, and not required for anything else.
Overleaf's sync is manual in both directions, so pick one side to be the
one you edit and treat the other as a mirror. Editing both and syncing
afterwards produces conflicts that LaTeX resolves badly.

## Things that bite people in Overleaf specifically

**File names are case-sensitive here and not on Windows.**
`figures/Plot.pdf` referenced as `figures/plot.pdf` works on your laptop
and fails in Overleaf. mechcheck's FIG008 catches this before you notice.

**A missing figure compiles to a black box** rather than an error, so it is
easy to miss until it is printed.

**The compile timeout is short on the free plan.** A thesis with many large
figures can hit it near the end. Convert oversized raster images down to
the size they are actually printed at, and prefer PDF for anything drawn
rather than photographed.

**Overleaf keeps history for a limited window on the free plan.** It is not
a backup. Download the source occasionally, or keep the git mirror.
