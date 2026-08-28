# Getting started

Twenty minutes, once. Then you write.

## 1. Get your own copy

**On GitHub:** click *Use this template* → *Create a new repository*. Make
it private if your work is not public yet.

**Without GitHub:** download the ZIP from the green *Code* button. That is
all you need; nothing here requires git.

## 2. Fill in the title page

Open `main.tex`. The block near the top is the only place your name and
title appear:

```latex
\thesistitle        {A Title That Names the Contribution}
\thesistype         {Master's Thesis}
\thesisdegree       {Master of Science}
\thesisauthor       {Your Name}
\thesismatriculation{000000}
\thesisexaminer     {First Examiner}
\thesissecondexaminer{Second Examiner}
\thesissupervisor   {Your Supervisor}
```

For a Bachelor's thesis, change `\thesistype` to `Bachelor's Thesis` and
`\thesisdegree` to `Bachelor of Science`. If you are not at Ulm, uncomment
the three university lines below that block.

## 3. Replace the declaration

`backmatter/declaration.tex` contains a **placeholder**, not an official
text. Get the current wording from your examination office and paste it in.

This matters more than it looks. The declaration is prescribed, it changes
between years, and the clause about generative AI is new enough that a copy
from a friend who graduated last year is probably already out of date. A
thesis can be rejected on formal grounds for this alone.

## 4. Compile it once

In Overleaf: upload the folder as a project and press Recompile. See
[OVERLEAF.md](OVERLEAF.md).

Locally:

```bash
make
```

You should get a PDF of about twenty pages: title page, both abstracts, a
table of contents, six chapters of prompts, an appendix, the declaration,
and a one-line mechcheck report on the last page.

If that worked, the whole toolchain works. Everything after this is
writing.

## 5. Delete what you do not need

The structure is a starting point and not a requirement. A thesis that
builds a system and evaluates it fits the six chapters as they are. A
purely conceptual thesis may want Method and Results merged into one
chapter, and a thesis with two studies usually wants Method and Results
twice.

To remove a chapter, delete its file and its `\input` line in `main.tex`.
To add one, copy the pattern of an existing file. Chapters are numbered by
filename so that they sort in reading order; renumber freely.

## 6. Start writing

Each section holds a `\stub{...}` describing what belongs there. Replace
the stub with your text and delete the `\stub{ }` around it.

```bash
make progress    # how many are left, and where
make check       # what is mechanically wrong right now
```

Write in whatever order suits you. The introduction and the conclusion are
easiest to write last, and the method is easiest to write while you are
still running the study.

## 7. Before you hand in

1. Comment out `\def\thesisdraftmode{}` in `main.tex`. A leftover stub now
   stops the build, and the mechcheck report page disappears.
2. Run `make final`. That compiles the handed-in PDF and re-runs every
   check with warnings promoted to errors.
3. Run the online checks at least once: `make check-online`. They ask
   Crossref, OpenAlex and DBLP whether the work you cite exists. A DOI that
   points at a different paper is invisible to every other tool you have.
4. Read [SUPERVISOR-CHECKLIST.md](SUPERVISOR-CHECKLIST.md). It lists what
   no checker can see, which by then is the only thing left.

## Common trouble

**`File 'figures/example-plot' not found`** — the figure did not come
across, or your `.gitignore` swallowed it. The one in this repository
deliberately does not ignore `*.pdf`; if you replaced it with a standard
LaTeX `.gitignore`, that is the cause.

**Umlauts print as nothing** — the file was saved in an encoding other than
UTF-8. Save as UTF-8; every file here already is.

**The table of contents is out of date** — LaTeX needs another pass.
`latexmk` and Overleaf handle that themselves; a bare `pdflatex` does not.

**A rule fires and it is wrong** — that is a bug, and it is worth
reporting: <https://github.com/M-Colley/mechcheck/issues>. In the meantime,
switch it off for the one line and write down why:

```latex
\includegraphics{divider}  % mechcheck: off FIG002 -- decorative, nothing to describe
```
