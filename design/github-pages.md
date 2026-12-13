# GitHub Pages — documentation site concept

Status: initial website source and build setup implemented. Repository visibility is unchanged; public deployment and browser validation remain pending. See [website setup](../website/README.md).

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

## Technical implementation

The initial website uses [Zensical](https://zensical.org/docs/), the successor to Material for MkDocs. Zensical provides responsive documentation navigation, search and native Mermaid support. The exact version is pinned in the website requirements. The project is still evolving; review the framework and multilingual support before a stable public release.

The build stages an explicit allowlist of public-facing files from the repository. Canonical Markdown remains the only source for baseline configuration and explanation. The staging script adjusts relative links and GitHub alert syntax; it does not modify the source documents. The home page provides navigation and reads the baseline version from the reference manifest.

The publication workflow should build a private preview artifact on changes, with public deployment as an explicit action on main. GitHub Pages can expose site content even when the source repository is private; review licensing and the staged content before enabling it. For build instructions and publication prerequisites see [website setup](../website/README.md).

## Future interactive tools

- Ring sizing: total unique eligible devices, assigned IT devices, assigned business devices and configurable dynamic percentages; display the remaining dynamic pool, estimated ring counts and rounding caveat.
- Restart timeline: release time and timezone, actual discovery, restart pending, deadline and grace. Display calculated enforcement threshold separately from the service's compliance target; never imply an exact guaranteed restart time.
- Settings explorer: filter by policy owner, setting, applicable OS and requirement status, generated from the reviewed reference manifest.

Keep calculators client-side, with no tenant data collection. Version the calculations and test edge cases. Initial publication can be entirely static.

References: [GitHub Pages creation and visibility](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site), [Zensical publishing](https://zensical.org/docs/publish-your-site/).
