# The house style

Short rules, each with the reason it exists. Most of them are enforced by
`make check`, so you do not have to remember them — but knowing why a rule
exists is what stops you from working around it.

## Cross-references

**Use `\autoref`, never `Figure~\ref`.**

```latex
As \autoref{fig:response-time} shows, ...      % yes
As Figure~\ref{fig:response-time} shows, ...   % no
```

Writing the word yourself means two places have to stay in step, and it is
the half that goes wrong: a table that becomes a figure still announces
itself as a table. `\autoref` takes the word from the label's own type, so
it cannot disagree.

It also handles the non-breaking space for you. `Figure 7` must never break
across a line, and LaTeX only prevents that if you remember the tilde.

**Sections are the exception, and the checker knows it.** `\autoref` takes the
word from the *level* of the thing you point at, so a `\subsection` prints
"Subsection 3.2.1" where almost everyone writes "Section 3.2.1" at every
depth. Referring to the appendix prints "Chapter". So `Section~\ref{sec:x}`
is a legitimate choice and nothing will complain about it — while a missing
tilde there still will. This template sets `\subsectionautorefname` to
"Section" in `thesis.sty`, so `\autoref` is safe for sections here too if you
prefer it. Pick one and stay with it.

**Label prefixes say what the thing is:** `fig:`, `tab:`, `sec:`, `chap:`,
`app:`. A mismatched reference then stands out while you are reading the
source.

**Put `\label` directly after `\caption`.** LaTeX numbers a label from the
last counter step. A label above the caption silently points at whatever
came before it, and the reference is wrong in a way that reads correctly.

## Citations

**Use `\citet` when the authors are the subject of your sentence, `\citep`
when the citation is an aside.**

```latex
\citet{colley2020inclusive} show that ...              % yes
Colley et al.~\cite{colley2020inclusive} show that ... % no
This holds across modalities \citep{rouchitsas2019external}.
```

Spelling out the name duplicates something the bibliography style already
produces, so the two drift apart the moment the entry changes. It is also
just less to type.

**Get BibTeX entries from the publisher, not from a search engine.** ACM
DL, IEEE Xplore and SpringerLink each have an export button. The four
entries in `refs.bib` came from Crossref's API for exactly this reason.

**Every entry needs a DOI.** It is what makes a reference checkable, by
your reader and by `make check-online`.

**Run the online checks before you hand in.** They ask Crossref, OpenAlex
and DBLP whether the work you cite exists, and they catch three things
nothing else does: a DOI that does not resolve, a DOI that resolves to a
*different* paper than the one you cited, and a reference that no registry
has ever heard of. The last one is what a fabricated citation looks like,
and language models produce them fluently.

## Figures

```latex
\begin{figure}
  \centering
  \includegraphics[width=0.8\linewidth]{figures/example-plot}
  \caption{What the figure shows, ending with a period.}
  \label{fig:example-plot}
  \Description{What a screen-reader user hears instead of the image.}
\end{figure}
```

**Always give a width.** Without one the graphic renders at its native size
and silently overflows the text block.

**No file extension.** `{figures/plot}` lets LaTeX pick `.pdf` locally and
`.png` if that is what is there.

**Vector, not raster.** Save plots as PDF from whatever drew them. A
screenshot of a chart is the commonest reason a printed thesis looks
amateur, and it cannot be fixed later without redrawing.

**Draw figures with a script.** `tools/make-example-figure.py` shows the
pattern. A figure you can regenerate is one you can fix when a reviewer
asks for one more condition; a figure pasted in from somewhere else is one
you will redraw by hand at midnight.

**Do not carry meaning in color alone.** Roughly one male reader in twelve
cannot rely on it, and everyone printing in grayscale is in the same
position. Give each series a shape as well as a color, and say so in the
caption: "the dashed line (prototype)".

**Every figure is discussed in the text.** A figure nobody refers to is
either redundant or an oversight, and the sentence that refers to it should
say what to take from it rather than repeating the caption.

**Write `\Description`.** It does nothing in this template, deliberately.
It is the command the ACM template requires for every figure, so writing it
now means the alt text travels with the figure on the day a chapter becomes
a paper. Writing it later means writing it twice.

## Tables

**Caption above the table**, figure captions below. Mixing the two is a
formatting slip reviewers notice immediately.

**Use `booktabs`:** `\toprule`, `\midrule`, `\bottomrule`, and no vertical
lines at all. Vertical rules in a table are a habit from spreadsheets;
typographers have been arguing against them for a century, and the argument
is settled.

## Reporting statistics

Report every test in full:

> F(2, 46) = 4.71, p = .014, partial eta squared = .17

Each part answers a different question. The degrees of freedom make the
test interpretable at all. The exact *p* value says more than `p < .05`,
which throws away the difference between .049 and .0001. The effect size
answers the question a *p* value cannot: whether the difference is large
enough to matter to anybody.

**Report null results in the same detail.** A result reported thinly reads
as a result you wished were different.

**Report participants properly:** N, age as mean and standard deviation,
gender in the categories participants chose themselves, recruitment and
compensation. These come up as a revision request every single time they
are missing.

## Abbreviations

**Introduce each one exactly once, at first use**, then use it:

> An external human--machine interface (eHMI) lets an automated vehicle ...

Introducing it a second time forty pages later tells the reader you lost
track of your own document. Introducing one you then never use costs the
reader effort for nothing. Both are checked.

Field-specific abbreviations that genuinely need no expansion go in the
`ABB004` ignore list in `mechcheck.yaml`. Keep that list short: the outside
examiner who does not know your acronyms is exactly who the rule is for.

## Prose

American spelling throughout, consistently — that is what ACM venues
expect, and consistency matters more than the choice. No contractions:
"do not", not "don't". Sentences under about 45 words; past that, a
second-language reader loses the thread, and most of your readers are
second-language readers.

Write `e.g.,` and `i.e.,` with the comma. Use `--` for ranges (`10--20`)
and `\enquote{...}` for quotation marks.

## Suppressing a rule

Sometimes the rule is wrong, or right in general and wrong here. Say so in
the source:

```latex
\includegraphics{divider}  % mechcheck: off FIG002 -- decorative, nothing to describe
```

For a whole file, `% mechcheck: off-file THE007 -- reason` on the first
line. `frontmatter/abstract-de.tex` does this, because a German file in an
English thesis is deliberate there.

Suppressing a rule is fine. Suppressing it without writing down why is how
a checker turns into decoration, and then nobody reads it at all.

If a rule fires and it is simply wrong, that is worth reporting:
<https://github.com/M-Colley/mechcheck/issues>. False positives are the
most useful thing you can send, because a checker earns its authority by
not crying wolf.
