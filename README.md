# Tuấn Khương — Living Academic Portfolio v2.0

A static academic website for https://tkmnote1.github.io/. English content is maintained in Markdown, and a Python builder generates the deployable `docs/` directory. The release includes the existing 19 pages plus 7 new pages. No private drafts, invented publications or unverified empirical results are included.

## Update the existing GitHub repository (without recreating it)

1. Review the public content before uploading. Download or clone your existing `tkmnote1/tkmnote1.github.io` repository to a local folder. Keep its `.git` directory intact.
2. Extract this archive and copy its **contents** into that folder. Merge the existing directories and overwrite matching files. Do not create an extra enclosing directory or upload the ZIP as a site.
3. Review changes, commit and push to `main`. For the simplest deployment, retain **Settings → Pages → Deploy from a branch → main → /docs**. All generated files are included, including `docs/.nojekyll`.
4. After the deployment succeeds, open the website and check that the homepage says v2.0 and has a Current research section. Hard refresh if needed.

For a browser-only upload, upload `docs/`, `content/`, `assets/`, `scripts/`, `templates/` and root files using the existing repository's Upload files page. Keep the directory names. If the browser omits hidden files, retain the existing `docs/.nojekyll`. The optional workflow can be added separately using Git or GitHub's Create new file UI.

### Optional: automatic Markdown-to-Pages build

The included `templates/pages.yml` is a ready-to-use workflow that builds, verifies links and deploys to GitHub Pages with GitHub Actions. It is inactive by default so the existing branch deployment keeps working. To activate it, switch **Settings → Pages → Source → GitHub Actions**, then copy `templates/pages.yml` to `.github/workflows/pages.yml` (create the path if needed) and commit. Run the workflow from the Actions tab if necessary. Do not enable both deployment methods at once. Automated deployment was not executed against your GitHub account as part of this release.

## Local preview and maintenance

Preview the included HTML: `python -m http.server 8000 --directory docs`, then open http://localhost:8000/.

For source changes:

```sh
python -m pip install -r requirements.txt
python scripts/build.py
python scripts/check.py
```

Commit source and generated files together for branch-based deployment. With GitHub Actions enabled, the build runs from the source on each push.

## Where to edit

| File | Purpose |
| --- | --- |
| `content/site.json` | Name, bio, verified affiliation, email, ORCID and Scholar URLs, optional portrait and education details |
| `content/research-status.json` | Homepage current focus and lifecycle milestone statuses |
| `content/current-research.md` | Current research question and evidence |
| `content/roadmap.md` | Research milestones and exit criteria |
| `content/timeline.md` | Dated decisions and releases |
| `content/open-questions.md` | Candidate research questions |
| `content/library.md` | Curated mathematical library, PDF/Typst links |
| `content/publications.md` | Verified bibliographic records only |
| `content/cv.md` | Academic CV; print or save as PDF from the website |
| `content/journal-YYYY-MM-DD.md` | New research journal entry |
| `content/note-*.md` | New mathematical notes |
| `assets/library/` | Reviewed public Typst/PDF resources |

For a new journal entry copy `templates/journal.md` into `content/journal-YYYY-MM-DD.md`. The journal index, homepage, RSS and search index are rebuilt automatically. New `note-*.md` files appear in the Notes index automatically; add curated links to the Library manually. Add new project links to `content/projects.md`. Update the `updated` date in `content/site.json` when appropriate.

To add a real portrait, copy it into `assets/` and set `portrait` to e.g. `assets/portrait.jpg` in `content/site.json`. Empty identity fields are intentionally omitted. The optional ORCID and Scholar values must be actual https URLs; do not publish a personal contact address unless you want it public. Set `education_details` to verified text, or directly edit the CV. No invented credentials or institutional affiliation are included.

The included `.typ` notes are source examples; they have not been compiled in this environment. MathJax loads from a CDN. Keep private manuscripts, tokens and sensitive results outside this public repo, including Git history.
