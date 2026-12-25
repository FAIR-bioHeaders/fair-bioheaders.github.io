---
title: "Deposited materials"
permalink: /deposited-materials/
excerpt: "Verified public deposited materials and persistent records for FAIR BioHeaders."
sitemap: false
---

FAIR BioHeaders coordinates deposits across K-REx, CaltechDATA and Zenodo. The
authoritative strategy is
[docs/DEPOSITION-STRATEGY.md](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/blob/66b935c78c26778ef8c0115ee931e78733346872/docs/DEPOSITION-STRATEGY.md).
This page lists only materials whose public record identity, version, destination
and publication state have been verified. Planned or held material is not listed
as deposited.

## How to cite a deposit

Use the version DOI for the exact release you ran. A concept DOI groups
multiple versions. For example, the Rust core and the historical toolkit
share a Zenodo concept, while the Python toolkit now has its own.
See the [full release index](https://github.com/FAIR-bioHeaders/FHR-Citation/blob/main/docs/EXTERNAL-DEPOSITS.md)
for earlier versions and workflow archives.

## Verified deposited materials

| Resource | Link | Description |
| --- | --- | --- |
{% for record in site.data.deposited_materials.records %}| {{ record.resource }} | [{{ record.link }}]({{ record.link }}) | {{ record.description }} |
{% endfor %}

## Planned materials

Candidates and routing decisions are tracked in
[issue #311](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/311);
the Zenodo DOI and community ledger is tracked in
[issue #299](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/299).

The Rust migration report is a K-REx candidate. The microPublication
pilot follows a separate CaltechDATA process. Neither appears in the table
until its public record can be verified.
