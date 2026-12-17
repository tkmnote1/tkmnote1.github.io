# Tuấn Khương — Living Academic Portfolio

A static, English-language academic website for `tkmnote1.github.io`. The `docs/` directory contains the complete deployable website. No build or backend is required on GitHub Pages. The source content is maintained in Markdown. MathJax loads from a CDN for mathematical typesetting; content remains accessible as plain TeX without a network connection.

## Deploy to GitHub Pages

1. Sign in to GitHub as **tkmnote1** and create a public repository called **tkmnote1.github.io**. Review the public content first; do not upload private research materials.
2. Unzip the archive. Upload the contents of this project folder (including `docs/`, `content/`, `scripts/`, `assets/`, `README.md`, and `requirements.txt`) to the root of the repository. Use Git or GitHub Desktop to preserve the directory structure and the hidden `docs/.nojekyll` file. Do not upload the ZIP as the website.
3. Open **Settings → Pages**. Under Build and deployment, choose **Deploy from a branch**, select `main` (or your default branch), then `/docs`, and save.
4. Once GitHub completes deployment, open `https://tkmnote1.github.io/`.

### Local preview

Open `docs/index.html` directly, or serve it:

```sh
python -m http.server 8000 --directory docs
```

Visit http://localhost:8000/. No installation is needed to preview the built pages.

### Edit and regenerate

```sh
python -m pip install -r requirements.txt
python scripts/build.py
python scripts/check.py
```

Edit `content/site.json` for personal details and the date of last substantive update. Edit Markdown in `content/` to change pages. For a new journal entry, copy `templates/journal.md` to `content/journal-YYYY-MM-DD.md`, fill it in, add its link to `content/journal.md`, and rebuild. Homepage and RSS journal lists update automatically. To add a note or project, add a Markdown file and a link to its index page. For home research cards, edit `scripts/build.py`. Commit source and generated `docs/` together. No private drafts or secrets should be stored in this public repository (including its commit history).

### Content review before publication

The introductory text and research statuses are a draft based on known interests and progress. Confirm institutional affiliation, preferred name formatting, CV details, and research descriptions. The site intentionally does not disclose detailed unpublished protocols, manuscript files, private repositories, unverified results, contact email, or credentials. Replace the monogram with a real photo only if desired. Publications are empty until verified records can be added. The CV is printable to PDF via the browser.

### Maintenance

- Keep project status current: exploratory, active, completed, or released.
- Separate hypotheses from evidence, and distinguish preprints from peer-reviewed work.
- Include public artifact links only after verification and permission to share.
- Review the journal weekly and publish only meaningful changes.
