# Argus documentation

Source of **https://docs.onebyphantom.com**: the user guide for [Argus](https://onebyphantom.com) server monitoring.
Built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/); every push to `main` deploys.

## Edit locally

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/mkdocs serve          # http://127.0.0.1:8000, reloads on save
.venv/bin/mkdocs build --strict # what CI runs: broken links fail the build
```

Pages are Markdown in `docs/`; the navigation is in `mkdocs.yml`.

## Videos

Walkthrough videos are recorded automatically against a local demo of Argus (no real customer data):
`videos/demo/` starts the demo stack, `videos/record.py` records each scene with captions into
`docs/videos/NAME.mp4`. In a page, write `<!-- video: NAME | what it shows -->` and run
`python tools/embed_videos.py` to turn it into a player. Re-record when the product's UI changes.

## Deploy

`.github/workflows/deploy.yml` builds on every push and pull request, and on `main` uploads the site to
the docs bucket and refreshes the CDN. AWS access uses GitHub OIDC: a role only this repository's `main`
branch can assume, allowed only to update the docs site. No keys are stored in the repository.
