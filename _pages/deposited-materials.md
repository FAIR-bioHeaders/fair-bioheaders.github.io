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
These include the gff3-validator first Zenodo deposit, further Nextflow releases,
first releases for the language libraries, the Janeway plugin pilot release,
K-REx grey-literature reports, CaltechDATA pilot data, and the separate Fulcrum
book lane. Specification v0.7.0 and toolkit v0.12.0 are already published and
listed above; the historical Java snapshot is listed above at its verified
archival DOI. None of these is a published deposit until its record is verified.
