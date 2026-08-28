# Thesis build.
#
#   make            build the PDF
#   make check      run the mechanical checks
#   make fix        apply the corrections that are unambiguous
#   make progress   how many stubs are left
#   make final      the version you hand in (fails if anything is unfinished)
#   make clean      remove build products
#
# None of this is required. You can write the whole thesis in Overleaf and
# never run make once; see docs/OVERLEAF.md.

MAIN      := main
BUILD_DIR := build
LATEXMK   := latexmk
MECHCHECK := mechcheck

.PHONY: all pdf check check-online fix baseline progress final overleaf-zip figure update-mechcheck verify clean help

all: pdf

pdf:
	$(LATEXMK) -pdf -outdir=$(BUILD_DIR) -interaction=nonstopmode -file-line-error $(MAIN).tex

# --offline skips the rules that ask Crossref, OpenAlex and DBLP whether
# your references exist. Fast, and it works on a train.
check:
	$(MECHCHECK) check . --offline --build-dir $(BUILD_DIR)

# The full run, including reference verification. Worth doing weekly, and
# certainly before you hand in.
check-online:
	$(MECHCHECK) check . --build-dir $(BUILD_DIR)

fix:
	$(MECHCHECK) fix . --dry-run
	@echo ""
	@echo "That was a dry run. To apply it:  $(MECHCHECK) fix ."

# Freeze today's findings so that only new ones fail. Use this when you
# inherit a document rather than starting one.
baseline:
	$(MECHCHECK) baseline .

# The pattern deliberately carries no backslash: what a backslash means
# inside a Makefile recipe depends on make, on the shell and on which grep
# is installed, and "stub{" appears nowhere else in these files anyway.
progress:
	@echo "stubs still to write:"
	@grep -ro 'stub{' chapters frontmatter backmatter 2>/dev/null | \
	  cut -d: -f1 | sort | uniq -c | sort -rn
	@n=$$(grep -ro 'stub{' chapters frontmatter backmatter 2>/dev/null | wc -l); \
	  echo ""; echo "$$n total"

# The handed-in version. Comment out \def\thesisdraftmode{} in main.tex
# first: that turns every remaining stub into a compilation error and
# removes the mechcheck report page from the end of the PDF.
final:
	@if grep -q '^[^%]*def.thesisdraftmode' $(MAIN).tex; then \
	  echo "main.tex is still in draft mode."; \
	  echo "Comment out the draft-mode line near the top of main.tex,"; \
	  echo "then run make final again."; \
	  exit 1; \
	fi
	$(LATEXMK) -pdf -outdir=$(BUILD_DIR) -interaction=nonstopmode -file-line-error $(MAIN).tex
	$(MECHCHECK) check . --stage final --build-dir $(BUILD_DIR)

# A ZIP in the shape Overleaf's "Upload Project" expects: main.tex at the
# top level, no build products. GitHub's own Download ZIP wraps everything
# in a folder, and Overleaf then cannot find a main document.
overleaf-zip:
	python tools/make-overleaf-zip.py

# Redraw the example figure. Copy this pattern for your own plots: a figure
# with a script behind it is one you can regenerate when a reviewer asks.
figure:
	python tools/make-example-figure.py

# The template's own self-test: nothing damaged, and zero findings.
# The README makes both claims, so something has to check them.
verify:
	python tools/verify-template.py

# mechcheck.sty is vendored, because Overleaf has no package manager for
# anything that is not on CTAN. This is how it stops being stale.
update-mechcheck:
	bash tools/update-mechcheck.sh

clean:
	$(LATEXMK) -C -outdir=$(BUILD_DIR)
	rm -rf $(BUILD_DIR) overleaf-upload.zip

help:
	@sed -n '3,10p' $(MAKEFILE_LIST)
