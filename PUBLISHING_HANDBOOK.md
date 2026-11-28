# Publishing handbook: Material for MkDocs on GitHub Pages

This handbook publishes the existing `Fundus-Quality-and-DR-Grading` project. It uses **GitHub Actions** to build Markdown with Material for MkDocs and upload the generated website to GitHub Pages. You do not need a separate hosting account or a `gh-pages` branch.

**Expected public address after a successful deployment:**

https://men31.github.io/Fundus-Quality-and-DR-Grading/

The steps below have not been run against your GitHub account. The local site has been built and checked; publication happens when you complete the GitHub steps.

## 1. Open the correct repository folder

Open a PowerShell terminal and run:

```powershell
Set-Location 'D:\GitHub_Code\Msc_Thesis_E2E_DiabeticRetinopathy_System\Fundus-Quality-and-DR-Grading'
git status
git branch --show-current
git remote -v
```

Confirm that the branch is `main` and `origin` points to:

```text
https://github.com/men31/Fundus-Quality-and-DR-Grading.git
```

Use this nested repository, not the parent workspace that contains the implementation repositories and `paper/`.

## 2. Install and preview

Python 3.13 is used by the included deployment workflow. Git and Python must be available in your terminal.

If `.venv` already exists from this setup, skip its creation:

```powershell
python -m venv .venv
```

Install the pinned documentation dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the local preview:

```powershell
.\.venv\Scripts\python.exe -m mkdocs serve
```

Open the address printed by MkDocs. With the current `site_url`, it is normally:

```text
http://127.0.0.1:8000/Fundus-Quality-and-DR-Grading/
```

Keep the terminal running while previewing. Markdown and stylesheet edits refresh the preview. Press **Ctrl+C** to stop it. These commands use the virtual environment directly, so PowerShell script activation is not required.

Before publication, inspect:

- The Overview, Image Screening, DR Grading, and Thesis & Code pages.
- Light and dark modes using the header toggle.
- Search, the narrow-screen navigation menu, figures, and captions.
- Both the **Open the thesis PDF** and **Download the thesis** buttons.

## 3. Build and check the website

```powershell
.\.venv\Scripts\python.exe -m mkdocs build --strict
```

The command should finish with `Documentation built`. Strict mode treats MkDocs warnings as build errors; resolve any broken content links before continuing.

Your authoritative thesis is **`main.pdf` in the repository root**. The `hooks/thesis.py` build hook copies it to `docs/assets/thesis.pdf`, and MkDocs publishes it as `site/assets/thesis.pdf`. The generated copies are ignored by Git. Commit the root PDF only; replace that file when updating the thesis.

To verify that the published copy is identical:

```powershell
Get-FileHash main.pdf -Algorithm SHA256
Get-FileHash site/assets/thesis.pdf -Algorithm SHA256
```

The two hash values must match. No thesis content is rewritten by the hook.

## 4. Upload the project to GitHub

Review the files first:

```powershell
git status --short
```

Stage the site source and root PDF explicitly:

```powershell
git add .github .gitignore README.md PUBLISHING_HANDBOOK.md mkdocs.yml requirements.txt hooks docs main.pdf
git diff --cached --stat
```

The staged files should not include `.venv/`, `site/`, `.legacy-html/`, or `docs/assets/thesis.pdf`. The ignore file excludes these local/generated paths.

Create the commit and push it:

```powershell
git commit -m "Publish research showcase with Material for MkDocs"
git push -u origin main
```

If Git asks for your identity on the first commit, configure your own name and email using `git config user.name` and `git config user.email`, then retry the commit. If authentication is required, follow Git Credential Manager's sign-in prompt. GitHub Desktop is also an option: add this existing repository, review the changes, commit to `main`, and choose **Push origin**.

If a push is rejected because GitHub already has commits, inspect `git fetch origin` and `git log --oneline --all --graph` before reconciling the histories. Do not use force-push as a routine fix.

## 5. Enable GitHub Pages with GitHub Actions

1. Open [the repository on GitHub](https://github.com/men31/Fundus-Quality-and-DR-Grading).
2. Select **Settings** in the repository navigation.
3. In the left sidebar, choose **Pages**.
4. Under **Build and deployment**, set **Source** to **GitHub Actions**.
5. Keep the included `.github/workflows/pages.yml`; no generated Jekyll workflow is needed.

If you previously selected **Deploy from a branch** with `main` and `/docs`, change it to **GitHub Actions**. The `docs/` folder now contains source Markdown; the workflow must build it first.

Public repositories can use GitHub Pages with GitHub Free. Availability for private repositories depends on the plan. The repository must also allow GitHub Actions. See [GitHub's Pages workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

## 6. Run the deployment

The first push may start the workflow before Pages is enabled. If that run fails at **Configure Pages**, enable Pages as above, then rerun it:

1. Open the repository's **Actions** tab.
2. Select **Build and deploy MkDocs**.
3. Select **Run workflow**.
4. Choose branch **main** and select **Run workflow** again.
5. Open the new run and wait for both **build** and **deploy** to succeed.

The workflow installs dependencies, runs `mkdocs build --strict`, uploads `site/`, and deploys that artifact. The PDF hook runs during the build. Pull requests run the build checks but do not deploy. Each later push to `main` repeats the deployment automatically.

The workflow grants Pages write access and an identity token only to its deployment job. You do not need to create a personal access token or change the repository's default workflow permissions to write access.

## 7. Verify the public site

Open the URL from the successful deployment or **Settings → Pages → Visit site**. The expected URL is:

https://men31.github.io/Fundus-Quality-and-DR-Grading/

Check each navigation item, the light/dark toggle, search, and figure loading. Open **Thesis & Code** and check the PDF link. Its expected address is:

https://men31.github.io/Fundus-Quality-and-DR-Grading/assets/thesis.pdf

Then check the site on a phone or narrow browser window. A successful build verifies generated files and links, but does not replace this visual check.

To make the site easy to find, return to the repository homepage, edit the **About** section using its gear icon, and set the **Website** field to the site URL. Pin the repository on your GitHub profile if you want it featured.

## 8. Update content later

| What to change | File |
| --- | --- |
| Homepage introduction and cards | `docs/index.md` |
| Screening explanation and results | `docs/screening.md` |
| Grading explanation and results | `docs/grading.md` |
| Thesis and implementation links | `docs/resources.md` |
| Thesis PDF | Root `main.pdf` |
| Figures | `docs/assets/figures/` |
| Colors and presentation | `docs/stylesheets/extra.css` |
| Navigation, theme, plugins | `mkdocs.yml` |
| Deployment | `.github/workflows/pages.yml` |

After editing, build locally, review your changes, commit, and push:

```powershell
.\.venv\Scripts\python.exe -m mkdocs build --strict
git status --short
git add docs mkdocs.yml hooks main.pdf
git diff --cached --stat
git commit -m "Update research showcase"
git push
```

Stage other files explicitly if you changed them. Wait for the new Actions run to succeed before expecting the live site to update.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `No module named mkdocs` | Install `requirements.txt` using `.venv\Scripts\python.exe`; run MkDocs with that same interpreter. |
| Missing thesis build error | Root `main.pdf` must exist and be committed. The generated copy under `docs/assets/` is not the source. |
| PDF looks like a text pointer | Store the actual PDF in Git; this workflow does not fetch Git LFS content. The build hook rejects pointer files. |
| Configure Pages fails | Set Pages Source to GitHub Actions and rerun the workflow. |
| Deployment waits for approval | Check the `github-pages` environment's protection rules and approve the run if your repository requires it. |
| Deployment is blocked by permissions | Check Actions policies and that the `github-pages` environment permits deployments from `main`. Retain the workflow's `pages: write` and `id-token: write`. |
| 404 immediately after setup | Check both jobs succeeded, then use the exact case-sensitive project URL shown by Pages. |
| Only Markdown or an old page appears | Confirm Pages Source is GitHub Actions, not `main` `/docs`, and that the most recent deployment succeeded. |
| Missing styles or figures | Check `site_url`, use relative links, and read strict-build errors. Do not open source Markdown or an old HTML file as the website. |
| Preview root URL differs | Use the full address printed by `mkdocs serve`, including the project subpath. |
| Old content after a successful deployment | Confirm the run's commit matches your latest push, then hard-refresh the browser. |

## Connect it to a future portfolio

Create a separate repository named `men31.github.io` for the personal portfolio. Add a project card there linking to this project's published URL. This project can keep its own figures, thesis, and deployment workflow. A personal homepage is not required to publish the project site.

## Material for MkDocs references

The current project uses the Material theme, not MkDocs' default theme. It enables color palettes, light/dark modes, icon cards, content tabs, search, navigation tabs, and code-copy buttons. Research figures remain the original thesis figures.

- [Material for MkDocs repository](https://github.com/squidfunk/mkdocs-material)
- [Color palettes and theme toggles](https://squidfunk.github.io/mkdocs-material/setup/changing-the-colors/)
- [Card grids](https://squidfunk.github.io/mkdocs-material/reference/grids/)
- [Icons](https://squidfunk.github.io/mkdocs-material/reference/icons-emojis/)
- [GitHub Pages custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

Dependencies are pinned in `requirements.txt`. Review upstream release and maintenance information before future upgrades, then rebuild and inspect the site.
