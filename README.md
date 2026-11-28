# Fundus Quality & DR Grading

A visual research showcase built with **Material for MkDocs**, based on Rapeephat Yodsungnoen's master's thesis at Suranaree University of Technology.

## Pages

- **Overview:** research questions, original thesis imagery, and selected results.
- **Image screening:** landmark localization, anatomical search regions, and suitability screening.
- **DR grading:** dataset distribution, confusion matrix, and class-level results.
- **Thesis & code:** full-thesis reference and implementation repositories.

Performance values are thesis-reported, not reproduced for this website. Figures are rendered from the existing thesis PDFs without changing their annotations or result values.

## Preview locally

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

Open the address printed by MkDocs, normally **http://127.0.0.1:8000/Fundus-Quality-and-DR-Grading/**. On macOS or Linux, use `.venv/bin/python` instead.

Build and check links with:

```powershell
.\.venv\Scripts\python.exe -m mkdocs build --strict
```

The generated website is written to `site/`, which is ignored by Git.

## Deploy to GitHub Pages

Follow the [step-by-step publishing handbook](PUBLISHING_HANDBOOK.md) for local preview, uploading to GitHub, Pages setup, deployment, verification, and troubleshooting.

1. In this repository on GitHub, open **Settings > Pages**.
2. Set **Source** to **GitHub Actions**, replacing the previous branch-based `/docs` setting if enabled.
3. Commit and push to `main`. The included workflow builds and deploys the site.
4. Confirm success in **Actions** before sharing its address.

Expected address after deployment: `https://men31.github.io/Fundus-Quality-and-DR-Grading/`.

The workflow builds pull requests without deploying them. It follows the [GitHub Pages custom workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages). The local migration does not publish the site.

## Edit content

Edit Markdown files in `docs/` and navigation in `mkdocs.yml`. Figures live in `docs/assets/figures/`, with captions next to each image in the Markdown pages. A small CSS file supplements the standard Material theme.

The site uses Material's light/dark palettes, icon cards, navigation tabs, content tabs, and search. A colored introduction and indigo/teal accents provide a consistent research-portfolio style.

The thesis buttons open the repository-root `main.pdf`. During every build, `hooks/thesis.py` copies it into the published assets. Keep the root PDF in Git; the generated copy is ignored.

| Website image | Original file in `paper/Msc_Thesis_Latex/Figures/` |
| --- | --- |
| `landmark-detection.png` | `Fig_Res_GP_IDRiD.pdf` |
| `macula-roi.png` | `Fig_Mat_ROI.pdf` |
| `aptos-distribution.png` | `Fig_Mat_dataset.pdf` |
| `grading-confusion-matrix.png` | `Fig_Res_grading_cm.pdf` |

The original hand-written site and evidence archive are preserved locally in `.legacy-html/`, ignored and excluded from publishing. The new site uses the thesis as its reader-facing source rather than separate evidence snapshots.

## Portfolio integration

Link this project from a future `men31.github.io` homepage. It remains a separate project site, so other projects can be added without combining their source repositories.
