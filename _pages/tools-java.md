---
layout: single
title: "Java tools — archived"
permalink: /tools/java/
excerpt: "Archived: the FAIR bioHeaders Java implementation is retained for historical reference and is no longer actively developed or supported."
---

**Archived: the FAIR bioHeaders Java implementation is no longer actively developed or supported. This page is retained for historical reference.**

The Java implementation is historical reference, not an active Rust binding target.
Existing releases, source, identifiers and license notices remain available with
their historical meaning. For current language options, see
[Language libraries](/language-libraries/); check each repository's own
supported operations and contract coverage before choosing a replacement.

## Archived source

- Archived repository: [FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java)
- Tested source revision documented below: `379facafef1356e42d6a1e567453db648a1287ab`
- Status: archived; no ongoing development, no planned Rust binding, and no upcoming Java releases.

## Historical setup (archived implementation)

The commands below describe the archived Java source build as it was documented.
They are retained for historical reference and do not promise current
compatibility with newer specifications, toolchains, or dependencies.

Use JDK 17 or later. The committed Maven wrapper resolves the dependencies.
Build from this source revision; the source version is `0.1.0-SNAPSHOT`.

```sh
git clone https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java.git
cd FAIR-bioHeaders-Tools-Java
git checkout 379facafef1356e42d6a1e567453db648a1287ab
./mvnw -DskipTests package
java -jar target/fair-bioheaders-java-0.1.0-SNAPSHOT.jar version
java -jar target/fair-bioheaders-java-0.1.0-SNAPSHOT.jar verify genome.fhr.fasta
```

The package command above is a build-only step: `-DskipTests` skips both unit
and conformance tests. Full validation needs additional pinned shared suites;
follow the [native acceptance instructions](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java/blob/379facafef1356e42d6a1e567453db648a1287ab/docs/NATIVE-ACCEPTANCE.md)
before relying on a locally built artifact. A successful package build alone is
not acceptance evidence.
Keep `target/lib/` alongside the jar when moving it: the jar manifest references
those runtime dependencies. This is a source-build workflow, not a Maven Central
coordinate or publication claim.

## Historical read and inspect example (archived implementation)

In a Java application with the built library and dependencies on its classpath:

```java
import java.nio.file.Path;
import org.fairbioheaders.BioHeaders;
import org.fairbioheaders.VerifyResult;

VerifyResult result = new BioHeaders().verifyFile(Path.of("genome.fhr.fasta"));
System.out.println(result.isValid());
System.out.println(result.computedChecksum());
for (var issue : result.issues()) System.out.println(issue);
```

The `verifyFile` call declares `IOException`; catch it or declare it on the
containing method. Validation findings are returned in `issues()`.

`BioHeaders` coordinates reading, checksum and cited-schema validation; inspect
issues as well as the boolean. Gzip/BGZF is transport, so checksum coverage is
against decompressed file bytes. This library verifies existing headers rather
than writing them. Its optional pinned draft/model lane is distinct from
released support and from GFF3 feature/biology validation.

## Historical support scope

The library API example was exercised against the packaged jar and its adjacent
dependencies: valid plain and gzip files passed, and a modified sequence failed
the checksum check. This example check is separate from full native acceptance.

This guide records source commit `379facafef1356e42d6a1e567453db648a1287ab` (tested source revision, November 20, 2026).
The build's released header set is FHR 2.1, FHP 1.2 and FHGFF3 1.2 from shared
v0.6.0. FHT and FHGM recognition at this pin is an explicit historical draft
lane, not support for the subsequently published v0.7.0/v0.8.0 contracts.
New specification or toolkit releases do not silently update archived Java support.
Use the [pinned README](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java/tree/379facafef1356e42d6a1e567453db648a1287ab/README.md) and
[capability documentation](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java/tree/379facafef1356e42d6a1e567453db648a1287ab/docs/) for detailed limits and API guidance.
The repository is archived; no further development is planned.

These are historical commands and API examples, not a claim that a new registry
artifact was published. Keep file/schema/parent/model verdicts separate and
never interpret a missing layer as verified. See [all tools](/tools/),
[Language libraries](/language-libraries/), and
[the browser lesson](/metadata-viewer/) for other workflows.
