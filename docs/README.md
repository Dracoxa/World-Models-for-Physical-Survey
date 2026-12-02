# Survey website

Static companion website based on the supplied anonymous manuscript and seven original figure PDFs. `assets/survey.pdf` is the manuscript associated with this website; the older `paper/` source and preview are preserved separately.

- Edit `index.html` and `assets/style.css`. When replacing a figure, update its PNG, PDF, and lossless WebP preview together.
- Rebuild the Table 9 PDF and SVG after an evidence update with `python3 docs/build_coverage_figure.py` (Matplotlib). Both exports and the interactive chart read `assets/data/evidence.json`.
- Validate with `python3 docs/check_site.py` from the repository root.
- GitHub Pages uses the `Deploy survey to GitHub Pages` Actions workflow.
- Initial setup: repository Settings → Pages → Source → GitHub Actions.
- No dependencies, build tools, tracking, secrets, or custom domain are required.

The visual style is adapted from https://zm2qs5nhks-collab.github.io/WM-survey-demo/ .
