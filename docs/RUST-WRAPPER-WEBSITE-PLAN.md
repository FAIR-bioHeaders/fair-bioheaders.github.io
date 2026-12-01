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
| Connect authoritative Python/R/Julia docs and Perl POD, registry/package pages and exact-version install/upgrade recipes. Link PyPI/CRAN/General/CPAN only after verified registry-publication evidence (exact version, publication date, install artifact); repo/source install docs may ship earlier with an explicit "source/development" label. | Planned. | Link matrix below. | Wrapper docs/release issues. |
| Keep per-language/type/serialization/core/ABI and platform support claims tied to installed-package/native-CI evidence; do not advertise new schema or browser support, replace pinned schema caches or silently repin toolkit examples through documentation work. | Planned. | Guardrails below. | Native CI/release evidence. |
| Preserve public URLs, citation keys/registered titles, frozen examples, provenance, local-file privacy and accessibility. Coordinate org-profile wording and avoid forking normative contracts or complete language reference manuals. | Planned. | Guardrails below. | Org profile #14. |
| Plan future fresh Jekyll/rendered-site, relevant existing checker/link/unit/browser/accessibility and deployed smoke evidence according to live repo guidance. Wrapper-native acceptance supplied by wrapper projects. | Planned. | Validation plan below. | Repo CI/toolchain. |
| Define staged documentation versus release-announcement updates and separate human merge/Pages publication gate. | Planned. | Gate section below. | Human authorization for Pages publication. |

## Inventory snapshot (2026-11-30, verified paths)

| Surface | Current path / claim | Proposed change / preserve | Owner / handoff | Gate |
| --- | --- | --- | --- | --- |
| Language-library hub | `_pages/language-libraries.md` (`/language-libraries/`, in nav). Live claims include Python published `fair-bioheaders` 0.13.1/PyPI, R/Node/Julia pinned source-install guidance, Java archived. | Preserve URL; keep Rust-core/wrapper split and JS-independent identity explicit; update a registry claim only with verified registry-publication evidence, and a docs/source link with a maintained source. | Website #80 impl PR; coordinate with #14/Tools #211. | Pages publication authorization before merge. |
| Python setup/API guide | `_pages/tools.md`. Currently documents PyPI install (`fair-bioheaders==0.13.1`) and CLI workflow. | Preserve URL; split Tools Rust core vs Tools-Python app/binding as evidence lands; keep the PyPI install claim tied to its verified published version and add new registry claims only with registry-publication evidence. | Tools-Python #3/#4, website #80. | Registry-publication evidence for registry claims (exact version, date, artifact). |
| R setup/API guide | `_pages/tools-r.md`. Pinned source-install commit; not registry release. | Preserve URL; add verified maintained docs/source links under a "source/development" label independently of CRAN; add a CRAN link only with registry-publication evidence. | Tools-R #30/#31. | Maintained-docs evidence for the source label; registry-publication evidence for a CRAN claim. |
| Julia setup/API guide | `_pages/tools-julia.md`. Pinned source install; Julia 1.12+ floor; not General release. | Preserve URL; add verified maintained docs/source links under a "source/development" label independently of General; add a General link only with registry-publication evidence. | Tools-Julia #22/#23. | Maintained-docs evidence for the source label; registry-publication evidence for a General claim. |
| Node.js guide | `_pages/tools-javascript.md`. Independent JS implementation. | Preserve JS-independent wording; do not present as Rust backend. | JS repo maintainers. | Evidence for any new claim. |
| Java archived guide | `_pages/tools-java.md`. Archived historical reference. | Preserve archived status. | Maintainers. | No unarchive. |
| Janeway plugin page | `_pages/janeway-plugin.md` (`/janeway-plugin/`). Plugin/integration surface; keep installability/endorsement claims evidence-gated. | Preserve URL; keep role wording consistent with Rust core/wrapper split and separate Janeway production-compatibility gates. | Plugin maintainers / website #80. | Evidence for any installability/endorsement claim. |
| Perl setup/API guide | **Gap:** no `_pages/tools-perl.md`. Perl client is named in `_pages/support.md` ("Language Bindings: ... Python, R, Julia, and Perl..."); no dedicated Perl setup/API page exists. | Create dedicated page only with verified POD/source/install evidence; otherwise keep gap documented and keep support/hub wording consistent. | Tools-Perl #3/#4. | Maintained-docs evidence for source guidance; registry-publication evidence for any CPAN claim. |
| Workflow recipes/examples | `_pages/guide.md` (choose header, current FHR-only workflow, install/combine/verify/convert, checks/versions/FAQ). | Preserve working verified commands; label source/development vs released; no silent repin. | Website #80 + Tools-Python docs. | Command/evidence verification. |
| llms/agent surfaces | `llms.txt` (repo root). | Keep role/surface descriptions consistent with Rust-core/wrapper split and registry-gate wording. | Website #80 / #14 coordination. | Same publication gate as site changes. |
| Specs/resources/support/nav | `_pages/specifications/index.md`, `_pages/resources.md`, `_pages/support.md`, `_pages/about.md`, `_pages/publications.md`, `_data/navigation.yml`, `_includes/`, `_layouts/`. | Preserve public URLs/citation titles; keep support wording consistent with Rust core/wrapper split; update links only with verified evidence. | Website #80 / #14 coordination. | Pages publication authorization. |
| Docs/check infra | `docs/` (excluded by `_config.yml`), `scripts/`, `package.json`, `playwright.config.mjs`. | Use for validation; no claim that source checks equal deployed evidence. | Repo maintainers. | CI/toolchain. |

Gaps/risks: live public registry/install claims already exist (especially Python 0.13.1) and must not be broadened into Rust-wrapper parity claims without registry-publication evidence. Perl has no dedicated setup/API page. `llms.txt` and guide/tool pages must stay consistent with #14/Tools #211.

## Role/wording map

| Component | Website wording | Must not claim |
| --- | --- | --- |
| Tools Rust core | Shared core/CLI/validation engine; authoritative implementation moving per Tools #205. | Complete parity for every wrapper/language before evidence. |
| Tools-Python | Python toolkit/applications and binding bridge; installed/source-built/PyPI states distinct. | PyPI availability before verified publication; authoritative JATS XSD ownership in Python. |
| R/Julia/Perl wrappers | Thin/native bindings at documented readiness; link to native docs/POD. | Registry availability/capability parity before registry-publication evidence. |
| JavaScript | Independent JS implementation; separate from Rust backend. | Rust-backed browser support. |
| Node/browser/Pyodide | Keep identities distinct where already documented. | New browser/runtime support from wrapper docs work. |

## Link matrix

| Link type | Allowed before publication | Allowed after publication |
| --- | --- | --- |
| Repo/source install docs | Yes, with exact branch/tag/commit and "source/development" label. | Yes. |
| Registry page (PyPI/CRAN/General/CPAN) | No, unless already published and verified (exact version, publication date, install artifact recorded). | Yes, with that recorded evidence. |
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
