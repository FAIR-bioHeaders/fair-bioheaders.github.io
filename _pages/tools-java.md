---
layout: single
title: "Java tools"
permalink: /tools/java/
excerpt: "Set up and use the Java library and CLI for FAIR BioHeaders, under active development with an opt-in shared Rust engine FASTA verification slice through Chicory."
---

## Active development

The Java implementation is under active development again (reactivated
2026-12-18): [FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java).
No new Java release or Maven Central package has been published; the Maven
project version remains `0.1.0-SNAPSHOT`.

The historical snapshot remains preserved and cited separately: GitHub release
[`archival-2026-11`](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java/releases/tag/archival-2026-11)
at source commit `e7879657fa212a3a514d171bcfb0edf8255f4b11` (tested source
revision `379facafef1356e42d6a1e567453db648a1287ab`), and Zenodo snapshot DOI
[10.5281/zenodo.24943920](https://doi.org/10.5281/zenodo.24943920) (concept DOI
[10.5281/zenodo.24943919](https://doi.org/10.5281/zenodo.24943919)). Current
development on `main` is distinct from that snapshot.

## Setup from source

Use JDK 17 or later; CI tests Java 17 and 21. Build this source tree rather than
expecting a registry artifact. The opt-in shared-engine slice adds the pinned
JVM host `io.github.fair-bioheaders:fair-bioheaders-core-wasm:0.9.0` from the
FAIR-bioHeaders-Tools release `core-v0.9.0`. Maven Central publication of that
host is pending, so verify and install its release jar and POM into the local
Maven repository first:

```sh
git clone https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java.git
cd FAIR-bioHeaders-Tools-Java
sh scripts/install-core-wasm.sh
./mvnw -DskipTests package
java -jar target/fair-bioheaders-java-0.1.0-SNAPSHOT.jar verify genome.fhr.fasta
```

`install-core-wasm.sh` downloads the exact official release jar and POM,
verifies their SHA-256 digests and installs them atomically into the local
Maven repository. It is not a Maven Central publication claim.

The package command is a build-only step: `-DskipTests` skips both unit and
conformance tests. Full validation needs pinned shared suites; follow the
[current README](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java#readme)
and
[native acceptance instructions](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java/blob/main/docs/NATIVE-ACCEPTANCE.md)
before relying on a locally built artifact. A successful package build alone is
not acceptance evidence. Keep `target/lib/` alongside the jar when moving it:
the jar manifest references those runtime dependencies.

## Verify with the default reader or the shared engine

The default `BioHeaders` reader is unchanged. In a Java application with the
built library and dependencies on its classpath:

```java
import java.nio.file.Path;
import org.fairbioheaders.BioHeaders;
import org.fairbioheaders.VerifyResult;

VerifyResult result = new BioHeaders().verifyFile(Path.of("genome.fhr.fasta"));
System.out.println(result.isValid());
System.out.println(result.computedChecksum());
for (var issue : result.issues()) System.out.println(issue);
```

`verifyFile` declares `IOException`; catch it or declare it on the containing
method. `BioHeaders` coordinates reading, SHA-512/256 checksum and cited-schema
validation; inspect issues as well as the boolean. Gzip/BGZF is transport, so
checksum coverage is against decompressed file bytes. This library verifies
existing headers rather than writing them. Its optional pinned draft/model lane
is distinct from released support and from GFF3 feature and biology validation.

To opt in to the shared Rust engine FASTA verification slice through its
Chicory WebAssembly host:

```java
import org.fairbioheaders.Options;

VerifyResult shared = new BioHeaders(
    Options.builder().enableSharedEngine(true).build())
    .verifyFile(Path.of("genome.fhr.fasta"));
```

The CLI equivalent is `java -jar target/fair-bioheaders-java-0.1.0-SNAPSHOT.jar verify --shared-engine genome.fhr.fasta`;
`-Dorg.fairbioheaders.sharedEngine=1` and `FAIR_BIOHEADERS_SHARED_ENGINE=1` are
also available. This path calls the pinned shared engine, not a new Java engine
implementation, and adds no JNI or native library. It verifies FASTA only:
GFA, GFF3, parent-link checks and draft-lane options return structured `engine`
errors and never silently fall back to the default reader. `Options.defaults()`
and `new BioHeaders()` keep the historical Java reader. The slice uses
`FhCore.load()`; compiled-mode `new FhCore(module, true)` behavior is not claimed
here (see FAIR-bioHeaders-Tools #338).

## Support scope and historical reference

Current `main` is active development. Its exact operations, supported inputs,
vector counts and open gaps are recorded in the repository's
[README](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java#readme),
[status notes](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java/blob/main/docs/STATUS.md)
and
[capability matrix](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java/blob/main/docs/CAPABILITY-MATRIX.md).
The opt-in shared-engine slice is separate from the unchanged default reader and
does not by itself adopt newer specification contracts. Publishing a
specification does not silently update a library's pins.

The preserved historical snapshot at source revision
`379facafef1356e42d6a1e567453db648a1287ab` documents released FHR 2.1, FHP 1.2
and FHGFF3 1.2 from shared v0.6.0. Its opt-in FHT and FHGM recognition is a
historical draft lane, not support for the subsequently published v0.7.0/v0.8.0
contracts. New specification or toolkit releases do not silently update archived
Java support. Use the
[pinned README](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java/tree/379facafef1356e42d6a1e567453db648a1287ab/README.md)
and
[capability documentation](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java/tree/379facafef1356e42d6a1e567453db648a1287ab/docs/)
for detailed historical limits and API guidance.

These are starting commands and API examples, not a claim that a new Maven
Central artifact or Java release was published. Keep file, schema, parent and
model verdicts separate and never interpret a missing layer as verified. See
[all tools](/tools/), [Language libraries](/language-libraries/), and
[the browser lesson](/metadata-viewer/) for other workflows.
