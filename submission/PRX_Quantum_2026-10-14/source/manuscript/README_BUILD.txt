Manuscript source package — narrative revision, 2026-10-14

main.tex and supplement.tex match the canonical project files. They use REVTeX 4.2 and manual thebibliography environments; BibTeX is not required.
Figures: fig0_schematic.pdf, fig1_tube_counts.png, fig2_frontier_twopanel.png.
main.aux and supplement.aux bootstrap reciprocal xr-hyper references.

Run in this directory:
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex

Keep main.pdf and supplement.pdf names for cross-document links.
Dependencies: revtex4-2, xr-hyper, hyperref, amsmath, amssymb, amsthm, mathtools, graphicx, booktabs, array, xcolor.
Built using TeX Live 2022. Current outputs: main 31 pages, supplement 15 pages.
The supplement's pre-existing float-placement warning was visually checked: all tables are present and complete.

Two full GPT-6-astra max audit rounds plus a precision-convention follow-up checked narrative, claim boundaries and layout. The expectation notation and asymptotic endpoint qualifications were repaired; core proof formulas were retained with denominator-parentheses corrections. Historical synthesis costs are reported at nominal tolerances, with the exact strict conversion and validation-subset scope documented. This is not independent proof certification. See the surrounding internal/ and audit/ records.
