# Configuration website

The website presents the Intune configuration in order. The reference manifest supplies the setting values; detailed explanations and original Microsoft sources remain in the repository. No framework, package installation or external fonts are required. The overview includes keyboard-accessible native dialogs for the configuration areas, rings and user experience. Without JavaScript, the links open the detailed GitHub documentation.

## Local preview

Run from the repository root with Python 3.11 or later:

```bash
python tests/validate_baseline.py
python website/build.py
python website/test_site.py
python -m http.server 8000 --directory site
```

Open http://localhost:8000. Rebuild after changing the manifest or template. The static output is in `site/`.

## GitHub Pages

The **Documentation website** workflow builds and validates previews automatically on main and pull requests. Publish the reviewed site via Actions > Documentation website > Run workflow > main, enabling **Publish the reviewed site to GitHub Pages**. Pages must use GitHub Actions as its source.

## Maintenance

Update the manifest for configuration decisions and the canonical Markdown for explanation and evidence. Keep the site short. Pending approvals and unverified settings are not deployment instructions. Do not put tenant-specific information in the site.

[Repository overview](../README.md) · [Website design](../design/github-pages.md)
