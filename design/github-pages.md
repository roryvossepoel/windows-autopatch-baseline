# Website design

The website is an implementation-first, single-page guide to the Windows Autopatch baseline. No documentation framework is required. The Markdown repository remains the detailed reference.

## Design

Follow the Intune configuration sequence: Autopatch group and deployment rings, update types, deployment settings, release schedules, cloud quality policies, and additional Settings Catalog settings. Show exact known values first, with concise notes and links to the detailed documentation. Keep Test and Last visibly unused, distinguish environment-specific percentages, and mark pending values explicitly. Do not present proposed quality approvals as verified configuration.

Use a polished, compact dashboard-like one-pager with a restrained blue/teal palette, an abstract laptop illustration, the three active ring cards and five clickable configuration areas. Keep the timing matrix and end-user experience visible on the overview. Exact settings and explanations open in native HTML dialogs. Use responsive CSS, no external scripts or fonts, and system light/dark mode. English remains canonical.

## Source and publication

Generate the tables from the reference manifest with a Python standard-library build script. Maintain detailed Markdown in GitHub rather than duplicating it in the site. Build and validate on pushes and pull requests. Public Pages deployment remains a separate manual workflow action.

See [website setup](../website/README.md). Original screenshots, confirmed cloud approvals and other open baseline decisions will be added when available.
