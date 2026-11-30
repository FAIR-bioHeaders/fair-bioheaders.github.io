# Website plan: Rust core and wrapper documentation/releases

**Status:** planning artifact for [FAIR-bioHeaders/fair-bioheaders.github.io#80](https://github.com/FAIR-bioHeaders/fair-bioheaders.github.io/issues/80).
**Agent:** Veronica (iceman-contributor-free, opencode-go) | **Family:** unknown
**Date:** 2026-11-30

Planning only. No website source/pages/navigation, generated assets, schema refresh,
or deployment is performed by this planning artifact. Merging to `main` can trigger
GitHub Pages deployment; do not merge a website PR without explicit authorization for
that publication consequence.

## Acceptance matrix

| Criterion | Status | Artifact / evidence | Dependency / gate |
| --- | --- | --- | --- |
| Inventory language-library hub, Python/R/Julia setup/API guides, Perl guidance gap, resource/repository tables, workflow recipes, examples, navigation, relevant llms/agent guidance. Preserve active worktrees/unrelated work. | Planned here; snapshot below. | This doc + current tree inventory. | None for inventory. |
| Plan Tools Rust-core versus Tools-Python application split and R/Julia/Perl thin-wrapper descriptions, preserving independent Node.js versus browser/Pyodide identities and native model/header distinctions. | Planned. | Role/wording table below. | Tools #205/#206, Tools-Python #3. |
| Connect authoritative Python/R/Julia docs and Perl POD, registry/package pages and exact-version install/upgrade recipes. Link PyPI/CRAN/General/CPAN only after separate release evidence; source/development guidance may ship earlier with accurate labels. | Planned. | Link matrix below. | Wrapper docs/release issues. |
| Keep per-language/type/serialization/core/ABI and platform support claims tied to installed-package/native-CI evidence; do not advertise new schema or browser support, replace pinned schema caches or silently repin toolkit examples through documentation work. | Planned. | Guardrails below. | Native CI/release evidence. |
| Preserve public URLs, citation keys/registered titles, frozen examples, provenance, local-file privacy and accessibility. Coordinate org-profile wording and avoid forking normative contracts or complete language reference manuals. | Planned. | Guardrails below. | Org profile #14. |
| Plan future fresh Jekyll/rendered-site, relevant existing checker/link/unit/browser/accessibility and deployed smoke evidence according to live repo guidance. Wrapper-native acceptance supplied by wrapper projects. | Planned. | Validation plan below. | Repo CI/toolchain. |
| Define staged documentation versus release-announcement updates and separate human merge/Pages publication gate. | Planned. | Gate section below. | Human authorization for Pages publication. |

## Inventory snapshot (2026-11-30)

- Navigation/data: `_data/navigation.yml`, `_includes/`, `_layouts/`.
- Pages: `_pages/about.md`, `guide.md`, `resources.md`, `publications.md`, `specifications.md` area, `metadata-viewer.md`, `table-builder.md`, support page, and `language-libraries.md` (`/language-libraries/`, currently in nav/resources).
- Docs (excluded from Jekyll build per `_config.yml`): `docs/` contains design/maintenance/schema-reference notes.
- Checks/scripts: `scripts/` includes site/check/test utilities; package.json/playwright present.
- Gaps/risks: `language-libraries.md` already carries live public claims (e.g. Python "Published `fair-bioheaders` 0.13.1..." and R/JS/Julia install/source states) that future Rust-core/wrapper updates must govern carefully; resources/guide also contain tooling references needing split wording.

## Role/wording map

| Component | Website wording | Must not claim |
| --- | --- | --- |
| Tools Rust core | Shared core/CLI/validation engine; authoritative implementation moving per Tools #205. | Complete parity for every wrapper/language before evidence. |
| Tools-Python | Python toolkit/applications and binding bridge; installed/source-built/PyPI states distinct. | PyPI availability before release; authoritative JATS XSD ownership in Python. |
| R/Julia/Perl wrappers | Thin/native bindings at documented readiness; link to native docs/POD. | Registry availability/capability parity without evidence. |
| JavaScript | Independent JS implementation; separate from Rust backend. | Rust-backed browser support. |
| Node/browser/Pyodide | Keep identities distinct where already documented. | New browser/runtime support from wrapper docs work. |

## Link matrix

| Link type | Allowed before publication | Allowed after publication |
| --- | --- | --- |
| Repo/source install docs | Yes, with exact branch/tag/commit and "source/development" label. | Yes. |
| Registry page (PyPI/CRAN/General/CPAN) | No, unless already published and verified. | Yes, with exact version and evidence. |
| API/reference docs | Yes if maintained. | Yes. |

## Validation plan

- `git diff --check` and scoped Markdown/link checks for doc-only planning PR.
- For future site changes: fresh Jekyll build, existing site checkers, link/unit/browser/accessibility checks as applicable, deployed smoke check after authorized deploy.
- Do not treat a source build as deployed/public evidence.

## Publication/merge gate

Merging to `main` can trigger GitHub Pages publication. Any future website implementation PR
requires independent cross-family approval, current-head green checks, addressed findings,
and explicit human authorization for the Pages publication consequence before merge.
This planning PR is docs-only under `docs/` (excluded by `_config.yml`), but still should
not be merged as routine without confirming the publication consequence gate.
