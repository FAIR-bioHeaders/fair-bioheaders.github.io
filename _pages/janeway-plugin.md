---
title: "Janeway plugin for FH* metadata"
permalink: /janeway-plugin/
excerpt: "Planning and readiness documentation for the FAIR BioHeaders Janeway integration, including accepted product direction, official upstream submission path, and current boundaries."
---

This page describes the planned FAIR BioHeaders (FH\*) Janeway integration for
genomic data-note workflows. It is a **planning and readiness page**, not a
claim of installable software, upstream acceptance, or production deployment.

## Current status

| Area | Status | Notes |
| --- | --- | --- |
| Plugin repository | Planning scaffold with bounded worker and route-integration slices | Source and backlog live in [FAIR-bioHeader-Tools-Janeway-Plugin](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin). The merged bounded worker slice ([PR #14](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/pull/14)) and bounded route-integration slice ([PR #18](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/pull/18)) are local validation only; they are not full Janeway integration, a supported release, or a deployment. The user-facing [article experience guide](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/blob/main/docs/ARTICLE-EXPERIENCE.md) (authors/editors/installers) is merged in the plugin repository ([PR #19](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/pull/19), merge commit `ae334d1`). |
| Janeway plugin install/release | Not available | No supported Janeway plugin installation command, supported runtime matrix, upstream listing, or production deployment is claimed. Installation, support, and rollback details will appear only when tested. |
| Product-direction backlog | Accepted direction; bounded route slice merged, rest planned | [Plugin #15](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/15) has a merged bounded local route-integration slice (independent settings, server-side enforcement, provenance, no-badge and fail-closed rules); it is not complete #15 acceptance. [#16](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/16), [#17](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/17), and [Tools #244](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools/issues/244) remain open backlog items unless their issue/PR state shows implemented, reviewed, and released evidence. |
| Official Janeway submission | Not submitted / not accepted | Official submission to the Janeway team is the preferred path, but no submission, listing, endorsement, or acceptance has happened. |
| Production compatibility (Q3b) | Evidence boundary | Local compatibility checks do not establish full-article or production Janeway compatibility. Production evidence remains a separate gate. |

## Purpose and repository

The plugin is intended to help Janeway journals and repositories handle
FH\*-bearing genomic data-note submissions with revision-aware verification,
editorial review, and approved metadata/publication outputs. The intended
workflow preserves original submitted bytes, verifies them through pinned FAIR
BioHeaders tooling, and keeps author/editor approval separate from publication.

- **Plugin repository:** [FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin)
- **Parent coordination:** [Specification #292](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/292) / [Project 13](https://github.com/orgs/FAIR-bioHeaders/projects/13)
- **Semantic/mapping foundation:** [Specification #249](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/249) and [Specification #56](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/56)
- **Website mapping reference:** [Metadata mappings (v1 reference)](/mappings/) ([website #84](https://github.com/FAIR-bioHeaders/fair-bioheaders.github.io/issues/84))

## Accepted product direction (not all implemented)

The 2026-11-30 maintainer direction records the following accepted product
direction. These are **requirements/direction**, not shipped behavior, unless
the linked issues/PRs and release evidence show otherwise.

- **Always-present article presentation:** an article FH\* HTML microdata table
  and a table-derived metadata/header download control.
- **Presentation modes:** local detached, embedded, and selected external data
  links, as supported by the accepted design and implementation evidence.
- **Submission routes:** three independently configurable capabilities for form,
  reference, and hybrid submission routes.
- **Verification reporting:** optional file-verification reporting. A
  report-linked “verified” status is only for report-backed verification; it is
  **deliberately absent** on form-generated metadata as an intentional display
  policy — even when a connected file (including hybrid external data) has its
  own verification report.
- **No recurring remote-monitoring/expiry requirement:** the accepted direction
  does not require recurring remote monitoring or expiry behavior.

Track the implementation backlog in:

- [Plugin #15 — independently enabled form, reference and hybrid submission routes](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/15)
- [Plugin #16 — select and verify exact external DOI and INSDC data files](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/16)
- [Plugin #17 — download FH metadata from the article microdata table](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/17)
- [Tools #244 — Rust microdata-table to FH metadata export for Janeway downloads](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools/issues/244)

## Forward-only and scope boundaries

- **Forward-only deployment:** the accepted direction is for subsequent
  submissions/publications after plugin activation. Articles published before
  plugin implementation/activation are outside this feature’s retrofit scope.
  No legacy-table reconstruction/backfill gate is implied.
- **Bounded slices are not full plugin completion:** the merged bounded worker
  slice validates the local contract and installed-backend execution path, and
  the merged bounded route-integration slice adds local route settings,
  server-side enforcement, provenance normalization and fail-closed rules.
  Neither provides Janeway hooks/UI, permissions in a live Janeway deployment,
  publication gating, DOI registration, production storage adapters, or
  full-article JATS integration. External file selection (#16) and the
  article table/download (#17) remain pending dependencies.
- **FHR first:** begin with FHR. Other FH\* types require demonstrated contract,
  toolkit, binding, and integration support before being claimed.
- **Profile 0.1.1 boundary:** NPP mapping profile 0.1.1 is a corrected mapping
  profile, not FHR schemaVersion and not a toolkit/Rust release. Do not claim
  artifact-specific adoption from historical draft.2 acceptance or from source
  corrections alone; check the live artifact-specific adoption decision.
- **Q3b production-evidence boundary:** local Janeway/Postgres compatibility and
  wrapped-fragment checks do not establish full-article or production
  compatibility. Full production compatibility requires actual instance/OAI/JATS
  surfaces, read-only config/storage facts, installed plugins/theme, sandbox,
  and Custom-Styling coexistence evidence as applicable.

## Preferred official upstream submission path

Official plugin submission to the Janeway team is the preferred path. The
project should implement and validate the plugin in
[FAIR-bioHeader-Tools-Janeway-Plugin](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin)
first, then offer a pinned candidate through the Janeway team’s confirmed
submission/review route.

This is **not** an accepted submission, listing, endorsement, or installation
guarantee. As of 2026-11-30, there is no documented public third-party Janeway
plugin upload/approval process established for this project.

Before any formal candidate submission:

1. Implement and validate the candidate in the plugin repository.
2. Prepare repository/pinned commit, intended workflow, maintenance contact,
   tested Janeway/Python/dependency versions, journal/repository surface
   coverage, installation/rollback instructions, test evidence, and known
   limitations.
3. Ask Janeway maintainers through an appropriate upstream route about the
   actual requirements for external maintenance, listing/documentation, separate
   plugin contribution, or core changes.
4. Treat upstream feedback, NPP administrator approval, staging installation,
   supported release, Zenodo archive, and production deployment as separate
   milestones with their own evidence.

Useful upstream references:

- [Janeway issue tracker](https://github.com/openlibhums/janeway/issues)
- [Janeway contribution guidance](https://github.com/openlibhums/janeway/blob/master/CONTRIBUTING.md)
- [Janeway plugin documentation](https://janeway.readthedocs.io/en/v1.7.2/dev/plugins.html)
- [Janeway plugin listing](https://janeway.systems/pages/support/plugins/index)

## Verification layers and limitations

The planned integration must keep verification layers separate and visible:

- **Schema validity** — does the FH\* metadata conform to the selected contract?
- **Integrity** — do the exact bytes match the recorded checksum?
- **Supplied-parent identity** — do declared parent references match supplied
  candidates by digest/identity where applicable?
- **Biological/feature checks** — separately executed checks, not implied by
  schema or checksum success.
- **Projection/target validity** — JATS/HTML/DOI/microdata outputs are separate
  target checks and not the same as source validity.
- **Publication/deposit readiness** — separate operational decisions and gates.

Important limitations:

- A checksum match is not scientific certification.
- Replacing a source file or changing publication context invalidates earlier
  verification/approval for that revision.
- Corrections create new revisions; the plugin must not silently edit submitted
  headers or checksums.
- Remote references or header-only records cannot establish file integrity
  without the identified bytes.
- DOI metadata preparation does not register a DOI or authorize publication.
- No production, Q3b, adoption, endorsement, or deployment claim is made by
  this page.

## Related issues and records

- Plugin discovery/work plan: [Plugin #1](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/1), [Plugin #4](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/4), [Plugin #5](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/5)
- Submission/verification/production integration: [Plugin #2](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/2), [Plugin #3](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/3)
- Accepted-direction backlog: [Plugin #15](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/15), [Plugin #16](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/16), [Plugin #17](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin/issues/17), [Tools #244](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools/issues/244)
- Specification coordination: [Specification #292](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/292), [Specification #249](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/249), [Specification #248](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/248)
- Website context: [Website #84](https://github.com/FAIR-bioHeaders/fair-bioheaders.github.io/issues/84), [Website #87](https://github.com/FAIR-bioHeaders/fair-bioheaders.github.io/issues/87)
