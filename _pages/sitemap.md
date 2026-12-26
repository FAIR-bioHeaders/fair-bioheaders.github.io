---
layout: archive
title: "Sitemap"
permalink: /sitemap/
sitemap: false
---

- [Home and team](/)
- [Publications](/publications/)
- [Using FH*](/guide/)
- [Header type specifications](/specifications/)
  - [FHR schema reference](/specifications/fhr/)
  - [FHT schema reference](/specifications/fht/)
  - [FHP schema reference](/specifications/fhp/)
  - [FHGFF3 schema reference](/specifications/fhgff3/)
  - [FHGM native gene model records](/specifications/fhgm/)
  - [Metadata mappings (v1 reference)](/mappings/)
- [Tools and language guides](/tools/)
- [File header builder](/table-builder/)
- [FHGM model record builder](/fhgm-builder/)
- [Metadata viewer and lesson](/metadata-viewer/)
- [Deposited materials](/deposited-materials/)
- [Resources and citation](/resources/)
- [Privacy](/terms/)

## Publication pages

{% for publication in site.publications reversed %}
- [{{ publication.title }}]({{ publication.url }})
{% endfor %}

The [XML sitemap](/sitemap.xml) lists the pages intended for indexing.
