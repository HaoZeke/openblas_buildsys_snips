# Changelog

Notable changes to this repository appear in this file.

## [0.1.1] - 2026-12-30

### Added

- Documentation discovery metadata (`html_baseurl`, per-page canonical URLs, descriptions, Open Graph and Twitter Card tags, JSON-LD markup, `og-card.png`, `robots.txt`, `sitemap.xml`, and `llms.txt`).
- Repository release and standards configuration (`README.md`, `CHANGELOG.md`, `SECURITY.md`, `.editorconfig`, `cog.toml`, `.github/ttech-public-actions`).

### Fixed

- Restored `push` on `main` and `workflow_dispatch` triggers in `.github/workflows/build_docs.yml` while keeping pull request runs build-only.
- Corrected homepage typos in `docs/source/index.md` while keeping all retained build examples intact.
