# Changelog

## 0.5.0-draft — 2026-12-14

Confirmed automatic approval with zero days deferral for Quick machine recovery updates in Ring1, Ring2 and Ring3. Removed the earlier staggered QMR proposal. Updated the reference manifest, configuration website, guidance and validation checks. Other approval categories remain pending; routine client ring schedules are unchanged. Tenant configuration and recovery behavior have not been validated.

## 0.4.0-draft — 2026-12-13

Simplified the documentation website to a single configuration-first page generated directly from the reference manifest using Python, HTML and CSS. Removed the Zensical dependency; the detailed Markdown remains available in the repository. Refined the one-page visual design with interactive configuration, ring and explanation dialogs and a compact client timing matrix. No Intune settings changed.

Recommended assigned business workstations for Ring2, in addition to dynamic distribution. Documented active participation and immediate issue reporting for both early rings. Added reusable English invitation emails and updated the combined distribution example, implementation and validation guidance. Confirmed all five Autopatch update types as recommended, automatic approval of recommended drivers in all rings, and the Microsoft Edge Stable channel for every active ring. Confirmed fixed, supported feature update targets and a separate custom feature update release for controlled version upgrades. Clarified that devices below the target remain eligible for automatic upgrades to the approved version. Added a standalone, source-linked guide to update types, release cycles, policy ownership, Hotpatch baselines and end-user impact. Expanded the timing and user-experience documentation with definitions, effective deadline calculations, time-zone-aware Patch Tuesday examples for each ring, late-return scenarios, notification preference, mandatory restart stages and operational monitoring guidance. Added a structured capture checklist and reserved space for original Windows 11 25H2 screenshots. Third-party screenshot embeds were removed; original captures are pending. Added a Microsoft guidance comparison, the confirmed user-pause restriction and a proposed manual Windows Update scan setting. Confirmed manual scan access, added proposed supplemental policy controls, corrected QMR service-managed enablement, and added readiness/migration, troubleshooting, publication roadmap and website concept. No update timing settings changed. No website deployment enabled. Added the Ultimate Guide concept, curated Microsoft documentation and product-team blogs, and a continuous maintenance process. Added the initial Zensical website source, staged documentation build and navigation. Public deployment remains pending.

## 0.3.0-draft — 2026-12-13

Documented the recommended combination of dynamic distribution and explicitly assigned IT workstations in Ring1, including the exclusion of assigned devices from the dynamic pool, a worked example, per-ring membership recommendations and an implementation and validation checklist. Explicitly highlighted that Test and Last remain unused and must have no assigned device groups. No release schedule or quality approval settings changed.

## 0.2.0-draft — 2026-12-13

Replaced fixed percentages with size- and representativeness-based ring sizing. Recorded the saved Autopatch group and observed release schedules for all five rings, driver approvals, feature target, Edge channels and Microsoft 365 Apps channel. Distinguished observed settings from unconfirmed quality policy approvals and client policy details. Added illustrative sizing examples and updated validation checks. No tenant-specific group names or screenshots published.

## 0.1.0-draft — 2026-12-13

Initial reference design: 5/15/80 distribution, update ring and cloud quality policy matrices, device timelines, end-user restart experience, implementation and operations guidance, source references and validation checklist. All tenant/device validation remains pending.
