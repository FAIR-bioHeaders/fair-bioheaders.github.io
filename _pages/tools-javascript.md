---
layout: single
title: "JavaScript (Node.js) tools"
permalink: /tools/javascript/
excerpt: "Set up and use the Node.js source library for FAIR BioHeaders, built around the shared Rust engine's WebAssembly package."
---

## Setup

Use Node.js 20 or later (development uses Node 24). This ESM library runs its
checks in the shared Rust engine, `@fair-bioheaders/core` 0.9.0 (WebAssembly
interface 0.10), installed as an exact npm dependency. The wrapper package
`fair-bioheaders` itself is not published to npm; install this exact source
revision in your own Node project:

```sh
npm install 'git+https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-JavaScript.git#e5b52cb6ff78720d6c5b743d266c5a9ad4720468'
```

This installs the pinned engine from npm. It is separate from the browser
metadata lesson and from `gff3-validator`.

## Browser metadata checks

The [file header builder](/table-builder/) uses a separate
[browser entry point](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-JavaScript/blob/093394cc8ec8c47f18a0035e7da00ea7a3b6e02c/src/browser.js).
You can use the form without installing Node.js. The page loads its own
WebAssembly assets on the first eligible draft that passes the form checks.
It calls `validateMetadata()` on both the record and the YAML that you can
download. Your entries stay in the page.

If the engine cannot load, keep the page open, check your connection and
choose **Validate / Generate** again. Reloading clears your entries. After
any edit, validate again before downloading either format.

## Read, verify and strip

The API is asynchronous. Save as `read.mjs`, then run `node read.mjs` with your own
local file:

```js
import { inspectFile, stripFileTo } from 'fair-bioheaders';

const reading = await inspectFile('genome.fhr.fasta');
console.log(reading.outcome, reading.valid);
console.log(reading.selection); // type, release, rule, schemaFile, draft
console.log(reading.checksum);  // stated, computed, matches, coveredBytes
console.log(reading.metadata);  // header block as a JavaScript object
console.log(reading.errors, reading.warnings);
if (reading.valid) {
  await stripFileTo('genome.fhr.fasta', 'genome.plain.fasta');
}
```

`inspectFile()` streams a file in 1 MiB chunks and infers the container from the
extension; `inspectBytes()` and `inspectStream()` check bytes or an async iterable;
`validateMetadata()` validates a JSON or YAML metadata document without a data
file. `load()` loads the engine and returns its identity; importing the package
loads nothing.

A non-conforming file still resolves: inspect `reading.outcome` (`valid`, `invalid`,
`unsupported` for a release this build has no contract for, or `limit`) and require
`reading.valid === true` for acceptance. An invalid reading can have incomplete or
null selection and checksum layers. Promises reject for caller errors (`TypeError`
for bad input, `HeaderError` for a missing or unknown container), filesystem errors,
an unavailable or mismatched pinned engine (`EngineError`), and a header block that
stripping cannot delimit safely (`StripRejected`).

`stripBytes()`, `stripFile()` and `stripFileTo()` remove the leading header block
byte-for-byte; gzip or BGZF input is returned uncompressed. `stripFileTo()` writes
through a sibling temporary `.partial` file and replaces the output only on
success. Stripping does not validate the schema or checksum, so inspect the input
first and choose a new destination.

## Support at this revision

This guide records source commit `e5b52cb6ff78720d6c5b743d266c5a9ad4720468` (tested source revision, December 16, 2026).
The shared engine supplies the released header set from shared v0.8.0: FHR 2.1,
FHP 1.2, FHGFF3 1.2 and FHT 1.0, with older releases selected by the record's own
citation. Reading, validation, checksum verification and stripping are asynchronous.
An explicit `{drafts: [...]}` option opens a rule-V7 lane that retains historical
FHT and FHGM draft recognition and FHGM model reporting in JavaScript, and FHT C3
parent-link verification remains JavaScript against parent bytes the caller supplies.
Native FHGM is not implemented at this revision, and an unavailable or unsupported
layer is not a pass. There is no header writer, browser, Deno or Bun build, JSON-LD
or microdata reader, or synchronous API. The wrapper's `package.json` is still
`0.0.0`: it has no npm publication, tag or DOI of its own.

Use the [pinned README](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-JavaScript/tree/e5b52cb6ff78720d6c5b743d266c5a9ad4720468/README.md) and
[capability documentation](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-JavaScript/tree/e5b52cb6ff78720d6c5b743d266c5a9ad4720468/docs/) for detailed limits and API guidance.
Current development may have advanced; inspect changes before updating a pin.

These are starting commands and API examples, not a claim that a new wrapper
registry artifact was published. Keep file/schema/parent/model verdicts separate and
never interpret a missing layer as verified. See [all tools](/tools/) and
[the browser lesson](/metadata-viewer/) for other workflows.
