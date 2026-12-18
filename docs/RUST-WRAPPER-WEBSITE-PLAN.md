# Website Plan: Rust Core and Wrapper Documentation/Registry Destinations

Planning artifact for [FAIR-bioHeaders/fair-bioheaders.github.io#80](https://github.com/FAIR-bioHeaders/fair-bioheaders.github.io/issues/80).
Companion profile plan: [FAIR-bioHeaders/.github#14](https://github.com/FAIR-bioHeaders/.github/issues/14).
Parent coordination: [FAIR-bioHeaders-Tools#205](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools/issues/205).
Historical consumer inventory (closed, do not reopen): [FAIR-bioHeaders-Tools#211](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools/issues/211).

**Status:** Planning documentation. This file does not edit rendered public pages, generated assets, schemas, release workflows, or deploy the site. Merges to `main` can still trigger the Pages workflow; confirm publication consequence/authorization before merging.

> **Historical note (2026-12-16):** this planning artifact records the inventory
> and plan as of 2026-12-01. Its independent-JavaScript rows below are superseded:
> Tools-JavaScript now consumes the shared Rust engine through the published
> `@fair-bioheaders/core` WebAssembly package (spec 001, PR #36 at `e5b52cb6`),
> while its opt-in draft lane, FHGM model reporting and C3 parent-link checks remain
> separately staged in JavaScript; the wrapper package itself is not yet published
> to npm. See the current [JavaScript guide](/tools/javascript/) and Specification
> repository context; the dated plan rows are retained as history.
>
> **Later note (2026-12-18):** Java development reopened. See the active
> [Java guide](/tools/java/) and preserved historical snapshot citation. The
> archived Java row below records the 2026-12-01 planning state only.

## Settled registry matrix (maintainer direction, 2026-12-01)

| Component | Registry / discovery destination | Status | Notes |
| --- | --- | --- | --- |
| FAIR-bioHeaders-Tools (Rust) | crates.io | Intended; **not yet published** | Supersedes earlier #210 decision 19 deferring crates.io. Workspace crates currently `publish = false` (`fair-bioheaders-tools`, `fair-bioheaders-tools-bundles`, `fair-bioheaders-tools-capi`, `fair-bioheaders-tools-python`, checked 2026-12-01). Public/private crate split, crate names, owners, dependency order, and exact publication evidence required before any published-support claim. |
| Tools-Python | PyPI | Published package exists | `fair-bioheaders` 0.14.0 on PyPI checked 2026-12-01 (`https://pypi.org/project/fair-bioheaders/`, HTTP 200). Preserve existing names/versions/DOI lineages. |
| Tools-R | CRAN | Intended; **not yet published** | CRANDB lookup for `FAIRbioHeadersTools` returned 404 (2026-12-01). `DESCRIPTION` indicates Package FAIRbioHeadersTools Version 0.1.0. |
| Tools-Perl | CPAN | Intended; **not yet published** | MetaCPAN lookup for `Bio-FairHeaders` returned 404 (2026-12-01). Packaging identity requires confirmation; default branch is `licensing-guidance-perl`. |
| Tools-Julia | General registry (JuliaPackages discovery) | Intended; **not verified as registered** | Queried General registry path `F/FAIRBioHeaders/Package.toml` (exact `Project.toml` name/UUID: FAIRBioHeaders / `f3408912-9baf-4073-ad3f-ef1cab950432`) returned 404 (2026-12-01). JuliaPackages discovery follows General registration. |

Sources: [Cargo publishing](https://doc.rust-lang.org/cargo/reference/publishing.html), [Julia package registration](https://pkgdocs.julialang.org/v1/creating-packages/#Registering-packages), #205 registry-routing comment 2026-12-01.

## #80 acceptance matrix

| #80 criterion | Status | Evidence in this plan / repo | Remaining action | Owner / handoff |
| --- | --- | --- | --- | --- |
| Inventory language-library hub, Python/R/Julia setup/API guides, Perl guidance gap, resource/repository tables, workflow recipes, examples, navigation and relevant llms/agent guidance using current main tree. Preserve active worktrees and unrelated builder/readability work. | **Satisfied for planning** | Inventory snapshot below. | Future implementation PRs recheck current main and avoid unrelated worktrees/files. | Website implementation author. |
| Plan Tools Rust-core versus Tools-Python application split and R/Julia/Perl thin-wrapper descriptions, preserving independent Node.js versus browser/Pyodide identities and native model/header distinctions. | **Satisfied for planning** | Role/wording map below. | Implementation PRs apply wording only to in-scope pages. | Website implementation author. |
| Connect authoritative Python/R/Julia docs and Perl POD, registry/package pages and exact-version installation/upgrade recipes. Link registries only after separate release evidence. | **Satisfied for planning (targets mapped; evidence pending)** | Destination matrix now maps concrete doc/API/POD paths and source-pin vs future-registry recipes per language, with evidence gates. | Verify exact package identity/owner/version, registry page, install smoke, and capability matrix before any public registry claim or recipe publication. Perl POD/install recipe remains TBD until Tools-Perl docs exist. | Documentation handoffs: [Python #3](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Python/issues/3), [R #30](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-R/issues/30), [Julia #22](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Julia/issues/22), [Perl #3](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Perl/issues/3). Wrapper maintainers provide evidence; website author publishes only verified targets. |
| Keep per-language/type/serialization/core/ABI and platform support claims tied to installed-package/native-CI evidence; no new schema/browser support, no cache replacement, no silent repin. | **Satisfied for planning** | Staged wording and constraints below. | Implementation PRs include evidence per claim. | Website implementation author/reviewer. |
| Preserve public URLs, citation keys/registered titles, frozen examples, provenance, local-file privacy and accessibility. Coordinate org-profile wording; avoid forking normative contracts or complete language reference manuals. | **Satisfied for planning** | Constraints and affected-paths sections below. | Implementation PRs run relevant checks and preserve URLs/citations. | Website implementation author/reviewer. |
| Plan future fresh Jekyll/rendered-site, relevant checker/link/unit/browser/accessibility and deployed smoke evidence according to live repo guidance. | **Satisfied for planning** | Validation/readback sequence below. | Execute in implementation PRs. | Website implementation author. |
| Define staged documentation versus release-announcement updates and separate human merge/Pages publication gate. No source edit/generated asset/schema refresh/build/deployment in planning run. | **Satisfied for planning** | Staged wording + publication gate below. | Execute on implementation PRs. | Human maintainer/authorized merger. |

## Inventory snapshot (current main, rechecked 2026-12-01)

| Surface | Current path / URL role | Current claim/risk | Planned change class | Owner handoff | Evidence/gate |
| --- | --- | --- | --- | --- | --- |
| Language libraries hub | `_pages/language-libraries.md` (`/language-libraries/`) | Live public claims, including Python 0.13.1/PyPI wording; must not broaden into Rust-wrapper parity claims. | Update wording/staged registry links only with verified evidence. | Website maintainers + wrapper maintainers. | Registry/publication evidence per package. |
| Python guide | `_pages/tools.md` | Installation/command surface; can drift from published package. | Keep source/development vs PyPI states distinct. | Tools-Python docs owner. | PyPI page, version, install smoke. |
| R guide | `_pages/tools-r.md` | Source-install/native binding wording. | Add CRAN only after publication evidence. | Tools-R maintainers. | CRAN page, version, install smoke. |
| Julia guide | `_pages/tools-julia.md` | Source/General boundary must be explicit. | Add General/JuliaPackages only after registration evidence. | Tools-Julia maintainers. | General registry, Pkg smoke. |
| Node guide | `_pages/tools-javascript.md` | Independent JS implementation. | Preserve independence from Rust backend. | JS maintainers. | No Rust-backend claim. |
| Archived Java guide | `_pages/tools-java.md` | Archived/historical. | Keep archived; no active support. | Website maintainers. | N/A. |
| Janeway plugin page | `_pages/janeway-plugin.md` (`/janeway-plugin/`) | Plugin/integration boundaries. | Preserve boundaries; no production endorsement. | Plugin maintainers. | Q3b/compat evidence before claims. |
| Perl guide | **Gap**: no `_pages/tools-perl.md`; Perl named in `_pages/support.md`. | No dedicated page. | Add only with verified POD/source/install evidence. | Tools-Perl maintainers. | POD/source/install; CPAN before registry claim. |
| Workflow recipes/examples | `_pages/guide.md` | Commands and workflow recipes can become stale. | Preserve working commands; label dev/released. | Website + Tools-Python maintainers. | Command verification. |
| llms/agent surfaces | `llms.txt` | Public machine-readable summary. | Keep consistent with role/registry matrix. | Website maintainers. | Same publication gate. |
| Specs/resources/support/nav | `_pages/specifications/index.md`, `_pages/resources.md`, `_pages/support.md`, `_pages/about.md`, `_pages/publications.md`, `_data/navigation.yml`, `_includes/`, `_layouts/` | Public URLs/citations/provenance must be preserved. | Minimal updates for registry links/wording with evidence. | Website maintainers. | Link checks + human review. |
| Docs/check infra | `docs/` (excluded by Jekyll build), `scripts/`, `package.json`, `playwright.config.mjs` | Checks are source evidence, not deployed proof. | Use for validation; no public-surface change in planning PR. | Website maintainers. | CI logs. |

## Role/wording map

| Component | Website wording | Must not claim |
| --- | --- | --- |
| Tools Rust core | Shared Rust core/CLI/validation engine; crates.io intended destination. | crates.io availability before publication; wrapper parity before evidence. |
| Tools-Python | Python toolkit/applications and bridge during migration; PyPI distribution where verified. | Rust crate publication implied by PyPI; JATS XSD ownership in Python. |
| R/Julia/Perl wrappers | Thin/native bindings at documented readiness; source install until registry evidence exists. | CRAN/CPAN/General availability before evidence. |
| JavaScript | Independent JS implementation; separate from Rust backend. | Rust-backed browser support. |
| Node/browser/Pyodide | Keep identities distinct. | New browser/runtime support from docs-only work. |

## Destination matrix

| Component | Maintained documentation/API/POD source path | Actual public URL(s) | Intended registry/discovery link | Install/upgrade recipe (source pin vs registry) | Current availability (checked 2026-12-01) | Evidence required before published-support wording | Owner handoff (proposed) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rust core (FAIR-bioHeaders-Tools) | `README.md`, `docs/`, crate docs in `crates/*/src/lib.rs`, `crates/*/Cargo.toml` | <https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools> | `crates.io` crate pages TBD (not yet published) | **Source pin (dev):** `cargo install --git https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools --tag <tag>` or workspace path; verify exact tag/commit before documenting. **Registry (future):** `cargo add <crate>@<version>` only after crates.io publication. | **Not verified published**. Workspace crates `publish=false`; crates.io API 403 access-limited. | Public crate names/owners, exact version, crates.io pages, cargo install/add smoke, public/private crate split. | Tools Rust maintainers (maintainer confirmation required). |
| Tools-Python | `README.md`, `docs/` (e.g. `CAPABILITY-MATRIX.md`, `FHT-PUBLICATION-CANDIDATE.md`); Python API surface in package docs/README | <https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Python> ; <https://pypi.org/project/fair-bioheaders/> | <https://pypi.org/project/fair-bioheaders/> | **Registry (published, verify before reuse):** `python -m pip install --upgrade fair-bioheaders==<verified-version>`. **Source pin (dev):** `python -m pip install git+https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Python@<tag>` (verify tag/commit). | **Published** (PyPI 200; fair-bioheaders 0.14.0). | Exact version/date, install smoke, capability matrix before new claims. | Tools-Python maintainers. |
| Tools-R | `README.md`, `man/*.Rd` (roxygen Rd), `docs/`, `NAMESPACE`/`DESCRIPTION` | <https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-R> | `cran.r-project.org/package=FAIRbioHeadersTools` (intended; not yet published) | **Source pin (dev):** `R CMD INSTALL .` from verified tag/commit, or `remotes::install_github("FAIR-bioHeaders/FAIR-bioHeaders-Tools-R@<tag>")` after verification. **Registry (future):** `install.packages("FAIRbioHeadersTools")` only after CRAN publication. | **Not published** (CRANDB 404). | CRAN page, exact version, install smoke, capability matrix. | Tools-R maintainers (CRAN submitter confirmation required). |
| Tools-Julia | `README.md`, `docs/`, `Project.toml`, `src/` docstrings/API; `llms.txt` | <https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Julia> | General/JuliaPackages for FAIRBioHeaders (intended; not yet registered) | **Source pin (dev):** `Pkg.add(url="https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Julia", rev="<tag-or-commit>")` after verification. **Registry (future):** `Pkg.add(name="FAIRBioHeaders", version="<version>")` only after General registration. | **Not verified registered** (queried General `F/FAIRBioHeaders/Package.toml`, exact name/UUID FAIRBioHeaders/`f3408912-9baf-4073-ad3f-ef1cab950432`, 404 on 2026-12-01). | General registration, exact version, Pkg smoke, JuliaPackages discovery. | Tools-Julia maintainers (registrant confirmation required). |
| Tools-Perl | `docs/PLANNING_DOCS.md`, AGENTS; POD/API destination **TBD** (no root README on default branch `licensing-guidance-perl`) | <https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Perl> | `MetaCPAN/CPAN` distribution name TBD (not yet published) | **Source pin (dev):** clone verified tag/commit and install per repo instructions once documented; do not publish recipe before POD/install docs exist. **Registry (future):** `cpanm <Dist::Name>@<version>` only after CPAN publication and name confirmation. | **Not published** (MetaCPAN 404 for Bio-FairHeaders; identity unconfirmed). | Confirm package name, CPAN page, version, POD/README, install smoke. | Tools-Perl maintainers (CPAN publisher confirmation required). |

## Staged wording (concrete)

| Stage | Allowed wording | Required evidence | Forbidden wording |
| --- | --- | --- | --- |
| Planning | "Planned registry destination..." "Source/development docs..." | Plan/issue links. | "Available/install from registry" for unpublished targets. |
| Development / source-built | "Build/install from source at `<tag/commit>`..." | Repo URL, tag/commit, tested scope. | "Released/stable/general availability". |
| Release candidate | "Release candidate `<version>`; not yet published." | Candidate artifact/tag, checks, explicit non-publication. | "Published/available now". |
| Published | "Published `<package>` `<version>` on `<registry>`..." with exact install/docs links. | Registry page, version/date, install smoke, capability matrix. | Unscoped parity/support claims. |

## Ownership and consent

| Action | Proposed owner role | Consent/decision required | Notes |
| --- | --- | --- | --- |
| Update planning docs (#80 / this file) | Planning PR author (agent) + reviewer | No external consent; normal review/merge gates apply. | Docs-only. |
| Future website implementation PRs | Website maintainers/editors (human maintainer to confirm) | **Maintainer confirmation required** for named permanent editorial owner. | Also explicit Pages publication authorization before merge. |
| Registry publication evidence supply | Each wrapper/Rust maintainer | Maintainer/release-owner confirmation per registry. | No agent publication. |
| #211 handoff note | Comment only | None. | Do not reopen #211. |

If a maintainer decision remains after planning PR completion, post one concise decision request with decision/options/recommended default/owner/delay consequence. Do not invent consent.

## Validation, publication, and deployed-readback sequence (future implementation)

1. **Pre-edit check**: confirm current main, affected paths, and no unrelated active worktree overwrite.
2. **Source changes**: edit only scoped pages/docs; preserve URLs/citations/provenance/privacy/accessibility.
3. **Local/source validation**: `git diff --check`; Jekyll production build; `python3 scripts/check_site.py _site`; unit tests; browser/accessibility as applicable. Record NOT_RUN with reason.
4. **PR review**: independent cross-family approval at applicable head; address all findings; current-head green required checks.
5. **Publication authorization**: obtain explicit human authorization before merge because merge to main can trigger GitHub Pages publication.
6. **Merge**: follow repo merge protections/method; record merge commit and scope.
7. **Deployed readback**: verify live pages/sitemap/assets relevant to change on the deployed site; record timestamp, URLs checked, and evidence. Do not treat source build as deployed proof.
8. **Issue/project update**: comment evidence on #80/#14/#205 as appropriate; update Project 14 status.

## Publication/merge gate

Merging to `main` can trigger GitHub Pages publication. Any future website implementation PR requires independent cross-family approval, current-head green checks, addressed findings, and explicit human authorization for the Pages publication consequence before merge. This planning PR is docs-only under `docs/` (excluded by `_config.yml`), but the publication consequence gate must still be checked before merge.
