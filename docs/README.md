# Survey website

Static companion website for the r32 manuscript and its seven figures. `assets/survey.pdf` and `assets/survey-review.pdf` are the journal preview and the line-numbered review build. The matching LaTeX sources are in the repository’s `paper/` directory.

- Edit `index.html` and `assets/style.css`. When replacing a figure, update its PNG, PDF, and lossless WebP preview together.
- Validate with `python3 docs/check_site.py` from the repository root.
- GitHub Pages uses the `Deploy survey to GitHub Pages` Actions workflow.
- Initial setup: repository Settings → Pages → Source → GitHub Actions.
- No dependencies, build tools, tracking, secrets, or custom domain are required.

The visual style is adapted from https://zm2qs5nhks-collab.github.io/WM-survey-demo/ .
