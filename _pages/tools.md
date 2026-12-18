---
layout: single
title: "Tools and language guides"
permalink: /tools/
excerpt: "Choose a CLI, native library or local browser tool for FAIR BioHeaders."
---

Working in Python, R, JavaScript, Java or Julia? Start with the
[Language libraries page](/language-libraries/) for setup, APIs and support limits.

Choose the tool for the operation you need. A published contract does not mean
every language library implements it. Check the library's own capability table
before interpreting a result or enabling a draft lane.

| Tool | Start here | Scope |
| --- | --- | --- |
| Python toolkit | [Install and use the reference implementation](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools#readme) | File headers, conversion, writing and validation; published 0.13.1 includes normal FHT support |
| R | [R setup and reading](/tools/r/) | Native source package for reading, checksums and cited-contract validation |
| Node.js | [JavaScript setup and reading](/tools/javascript/) | Library around the shared Rust engine (WebAssembly); async reading, validation, verification and stripping |
| Java | [Java setup and reading](/tools/java/) | Active JVM library and verification CLI; unchanged default reader plus an opt-in shared Rust engine FASTA slice through Chicory |
| Julia | [Julia setup and reading](/tools/julia/) | Native source package for reading and verification |
| Browser | [Table builder](/table-builder/) | Prepare typed metadata and download HTML/YAML; structural checks only |
| Browser lesson | [JavaScript metadata examples](/metadata-viewer/) | Read, query, edit and display authored JSON/HTML metadata; independent of the Node package |

## Start with the Python command line

Create an isolated environment so this installation stays separate from other projects:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install 'fair-bioheaders==0.13.1'
bioheaders --help
```

## Keep your original data

Use a new destination when converting or stripping headers,
and recompute file-bound checksums after edits using the toolkit writer.
A valid metadata record is not evidence of biological correctness. Checksum,
parent-link and native model results are separate layers; unavailable evidence
means unchecked, not passed. GFF3 feature validation belongs to
[gff3-validator](https://github.com/FAIR-bioHeaders/gff3-validator), separately
from its metadata header.

## Before choosing a native library

The active R, Node.js, Java and Julia guides linked above describe pinned
**source builds** of their language packages, not registry installation or a
release announcement of those wrappers. The JavaScript library consumes the
published npm engine `@fair-bioheaders/core` 0.9.0 through WebAssembly and
supports the released FHR, FHP, FHGFF3 and FHT contracts from shared v0.8.0;
native FHGM is not implemented. The Java library is now under active
development and adds an opt-in FASTA verification slice on the shared Rust
engine through its Chicory JVM host (`fair-bioheaders-core-wasm` 0.9.0,
installed from the official GitHub release while Maven Central publication is
pending); its default reader remains unchanged and no new Java release or
Maven Central package is claimed. Each remaining library keeps its own supported
contract set; R and Julia do not acquire the Python toolkit's FHT support
automatically. New specification or toolkit releases do not silently update a
library's pins. See the [contract reference](/specifications/), [usage guide](/guide/)
and [citation guidance](/resources/) for shared concepts.
