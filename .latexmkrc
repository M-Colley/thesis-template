# latexmk settings.
#
# Overleaf reads this file too, so it deliberately says as little as
# possible: only the things that must hold in both places. The output
# directory is set from the Makefile instead, because pinning it here
# would change where Overleaf looks for the compiled PDF.

$pdf_mode = 1;          # pdflatex
$bibtex_use = 2;        # run bibtex, and clean up its files
$max_repeat = 5;        # enough passes for the table of contents to settle

# Warn about the two things that quietly produce a wrong PDF.
$silence_logfile_warnings = 0;

$clean_ext = 'bbl nav out snm synctex.gz run.xml %R-blx.bib';
