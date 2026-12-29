---
layout: single
title: "How FAIR BioHeaders works"
permalink: /how-it-works/
excerpt: "Four diagrams: a file's path from metadata to checked header, the software around the shared engine, its parts, and how a result is reached."
---

Four diagrams show what happens to a file, which software does it, and how a
result is reached. Select a diagram to see it at full size.

## What happens to a file

[![Metadata and a data file go into combine, which makes a file with a header. From that file, verify makes a report, convert gives the metadata, strip gives the data file without its header, and migrate gives a file with a current header.](/images/architecture/file-life.png){: width="1568" height="654"}](/images/architecture/file-life.png)

**Combine** puts the metadata and a checksum in front of the original data.
The other operations start from the file with its header:

- **Verify** checks the metadata and the checksum, and reports what passed and what did not.
- **Convert** copies the metadata out as YAML or JSON.
- **Strip** gives back the data without the header.
- **Migrate** moves an older header to the current specification.

## One engine for every language

[![The specification's schemas are built into the Rust engine. The engine is used through a C library, a Python package and a WebAssembly module. JavaScript runs on it. The Python toolkit, Java and Julia are moving over, R uses it for checksums so far, and Perl is planned. Galaxy and Nextflow use the Python toolkit.](/images/architecture/family.png){: width="1568" height="1222"}](/images/architecture/family.png)

The rules belong in one place, the Rust engine, so that every language gives the
same answer. A solid box runs on the engine today. A dashed box is moving over:

- **Python, Java and Julia** still use their own reader unless you turn the engine on. Java's engine mode reads FASTA only.
- **R** has its own reader and uses the engine for checksums.
- **Perl** is planned and has no usable module yet.

The [language libraries page](/language-libraries/) says what each library supports.

## Inside the engine

[![The C library, the Python package and the WebAssembly module all call one shared interface. It leads to the operations (verify, combine, convert, strip and migrate) and to other tools. Both use the same four parts: reading, rules, checksum and writing. The outcome is a report.](/images/architecture/inside.png){: width="1568" height="976"}](/images/architecture/inside.png)

The three ways into the engine share one interface, with the same options,
results and errors. Below it, each operation is built from four parts:

- **Reading** unpacks the file, finds the header and reads its metadata.
- **Rules** chooses the schema and checks the metadata against it.
- **Checksum** covers the whole file except the checksum line itself.
- **Writing** puts the header into text and replaces files safely.

## How a result is reached

[![A file with a header goes through six checks: header, metadata, version, schema, other rules and, for verify only, checksum. The result is the first that applies of limit, unsupported, invalid and valid.](/images/architecture/result.png){: width="1568" height="1716"}](/images/architecture/result.png)

The result is the first of these that applies:

1. **Limit:** the file went past a size or depth limit, so the reading stopped early.
2. **Unsupported:** the file cites a version that this engine does not know. It is never judged by another version instead.
3. **Invalid:** a check failed, or a needed check could not run.
4. **Valid:** every check passed.

A valid result is about the header and the bytes of the file. It does not say
that the biology is correct.
