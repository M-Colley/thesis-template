# figures/

Put figures here. `example-plot.pdf` is drawn by
[`../tools/make-example-figure.py`](../tools/make-example-figure.py) and is
safe to delete once you have your own.

**PDF for anything drawn, PNG only for photographs and screenshots.** A PDF
is vector: it stays sharp at any zoom and keeps its text as text. A chart
exported as PNG is the commonest reason a printed thesis looks amateur, and
by the time you notice, redrawing it is a day of work.

**Draw plots with a script, not by hand.** Commit the script next to the
figure. When a reviewer asks for one more condition, or when you realize
the axis should start at zero, the difference between a script and a
hand-made image is five minutes against an evening.

**Size the figure to how it will be printed.** Set the font size in the
plotting code, then include it at close to its natural width. Drawing a
figure large and scaling it to `0.4\linewidth` in LaTeX scales its labels
down too, and axis text ends up unreadable in print.

**Lowercase file names, no spaces.** Overleaf is case-sensitive and Windows
is not, so `Plot.pdf` referenced as `plot.pdf` works on your laptop and
fails in Overleaf. If a chapter later becomes an ACM paper, the production
pipeline additionally rejects file names outside `A-Z a-z 0-9 - _`.

**Keep the figures in version control.** The `.gitignore` in this
repository deliberately does not ignore `*.pdf`, which most LaTeX
`.gitignore` files do. A missing figure compiles to a black box on Overleaf
rather than an error, so it is easy to miss until it is printed.
