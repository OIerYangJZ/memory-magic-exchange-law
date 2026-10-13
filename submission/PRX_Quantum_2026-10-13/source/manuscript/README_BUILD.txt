Manuscript source package

main.tex and supplement.tex are REVTeX 4.2 documents with manual thebibliography environments. BibTeX is not required.
Figures: fig0_schematic.pdf, fig1_tube_counts.png, fig2_frontier_twopanel.png.
main.aux and supplement.aux bootstrap reciprocal xr-hyper references.

Run in this directory:
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex

Keep main.pdf and supplement.pdf output names for cross-document links.
Dependencies: revtex4-2, xr-hyper, hyperref, amsmath, amssymb, amsthm, mathtools, graphicx, booktabs, xcolor.
Built using TeX Live 2022.

This submission copy includes conservative summary alignment and five additional bibliography entries for works cited in the Supplemental Material. The surrounding submission folder contains the change record. No theorem, definition or proof was revised.

