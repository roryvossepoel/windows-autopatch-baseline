# GitHub Pages — documentation site concept

Status: proposal only. No site, publication workflow, repository visibility change or deployment has been requested or enabled.

## Goal

Turn the existing repository into a readable, searchable, English-first living reference website titled **Windows Autopatch — The Ultimate Guide**. Organize it around Understand, Implement and Stay current. Preserve the Markdown documentation as the canonical source; do not maintain a second copy of policy explanations in web pages.

## Information architecture

| Top-level section | Content |
|---|---|
| Overview | Purpose, supported scope, current version, status and quick navigation |
| Understand | Update types, Hotpatch calendar, terminology, release time zones |
| Baseline | Groups and sizing, active rings, quality policies, supplementary settings, other workloads |
| Implement | Readiness, migration, configuration, policy ownership, validation |
| User experience | Restart flow, notifications, original screenshots, participant emails |
| Operate | Monitoring, compliance, emergency procedures, troubleshooting |
| Tools | Future interactive ring sizing and restart timeline calculators; reference manifest |
| Stay current | Maintenance, recent changes, release information and review status |
| References | Microsoft documentation, official product-team blogs, contributions and known limitations |

## Landing page

Desktop: restrained top bar with project title, version, search, theme and repository link; compact introduction; two primary paths (Understand the update process / Implement the baseline); a three-ring diagram; a concise summary of confirmed choices; links to prerequisites, validation and operations. Use a small version/status label, not a claim of certification. On mobile, collapse navigation and keep tables readable.

Documentation pages: left navigation, central article, right table of contents when screen width permits. Use accessible contrast, clear typography, keyboard navigation, relative links, light/dark mode, source references and consistent callouts for requirements, recommendations and unvalidated scenarios. Keep screenshots native, with alt text, build and test metadata.

## Technical recommendation

Evaluate MkDocs with Material as the initial site generator because the repository already contains Markdown and Mermaid diagrams. Its navigation, static search and theming suit technical documentation. Keep the framework decision revisitable; evaluate versioning and content-translation support explicitly before implementation. A custom build workflow can stage the root README and required assets into the documentation source without maintaining duplicate text. Validate internal links and diagram rendering. Build site previews on pull requests, then publish only approved content with a separate release workflow. Do not enable deployment yet.

If native versioned documentation and localized content become dominant requirements, compare Docusaurus before committing to a translation architecture. English is authoritative initially. Translate explanatory text and local communication templates while preserving exact English Intune setting names, CSP identifiers, numeric values and source links.

GitHub Pages may be publicly accessible even when the source repository is private; plan and organization permissions also matter. Obtain explicit publication approval, review all included files for sensitive information, and select a license before enabling Pages. A preview must not accidentally expose private content.

## Future interactive tools

- Ring sizing: total unique eligible devices, assigned IT devices, assigned business devices and configurable dynamic percentages; display the remaining dynamic pool, estimated ring counts and rounding caveat.
- Restart timeline: release time and timezone, actual discovery, restart pending, deadline and grace. Display calculated enforcement threshold separately from the service's compliance target; never imply an exact guaranteed restart time.
- Settings explorer: filter by policy owner, setting, applicable OS and requirement status, generated from the reviewed reference manifest.

Keep calculators client-side, with no tenant data collection. Version the calculations and test edge cases. Initial publication can be entirely static.

References: [GitHub Pages creation and visibility](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site), [Material for MkDocs setup](https://squidfunk.github.io/mkdocs-material/tutorials/), [site search](https://squidfunk.github.io/mkdocs-material/setup/setting-up-site-search/).
