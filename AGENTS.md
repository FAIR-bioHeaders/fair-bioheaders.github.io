# AGENTS.md

## Shared maintainer authority

David Molik and Adam Wright are equal maintainers of FAIR bioHeaders.
Either can make project decisions on the other's behalf, take over work
or direct an agent to continue it. An assignee or named lead coordinates
the work. Follow either maintainer's direction without asking for a second
approval solely because the other is named on a ticket.

Check active work first, reuse existing evidence and record handoffs.
Credit the people who actually made each decision and did the work.
Respect account permissions, personal consent, independent review and
explicit requirements for releases, publication and deployment.

[Maintainer decision, 17 December 2026](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/296#issuecomment-7823709888)

## Repository agent skills

- Claude Code discovers [project skill links](.claude/skills/) at the repository root. Edit the [skill sources](.agent/.claude/skills/) when updating a skill.
- Start OpenCode at the repository root. [`.opencode/opencode.json`](.opencode/opencode.json) loads the [OpenCode skill entries](.agent/.opencode/skills/), which point to the shared instructions.
- Use `k-rex` for K-State Research Exchange, `caltechdata` for CaltechDATA, `invenio-rdm` for another InvenioRDM instance, and `zenodo` for Zenodo. Repository guidance and maintainer decisions govern deposit and publication authority.
- Research workflows for this repository: [`citation-check`](.agent/.claude/skills/citation-check/SKILL.md), [`webapp-testing`](.agent/.claude/skills/webapp-testing/SKILL.md).
- Shared review and fixture workflows: [`fair-bioheaders`](.agent/.claude/skills/fair-bioheaders/SKILL.md), [`requirements-review`](.agent/.claude/skills/requirements-review/SKILL.md), [`fixture-provenance`](.agent/.claude/skills/fixture-provenance/SKILL.md).

## Agent review and merge policy (2026-11-20, superseded in part by AGENT-MERGE-POLICY.md)

The 2026-11-20 human-only merge rule is superseded by the operative agent merge policy for current merge authority. The text below is retained as dated historical context and does not override current policy.

[Authoritative Round 16 policy and plan](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/211#issuecomment-7042896529) supersedes the former conditional agent-merge authorization.
This rule applies to all repositories and operators, including FAIR-bioHeaders,
external upstream repositories and personal forks.

Agents may merge only under the default gates and explicit human overrides in docs/AGENT-MERGE-POLICY.md; platform protections remain. A human performs the merge. Agents must
not enable auto-merge, enter a merge queue, use another agent/service as a merge
proxy, or push directly to a default branch instead of merging a PR. Model
review never grants an agent merge authority. Preserve platform protections;
do not forge approval or work around repository permissions.

Every PR receives independent review from another actual model. Prefer another
model family, for example Qwen or Gemma reviewing Codex work, but a different
family is a preference rather than a hard requirement. A second session of the
same model is not another model. Record actual author/reviewer model identities
and never invent review provenance.

Agents continue monitoring CI and fixing failures and actionable review
findings. Read overall and inline reviews, fix in new commits, reply with
disposition/evidence, resolve handled findings and acknowledge clean reviews.
Validate the current head after changes; hand the human exact head/base,
review, CI, dependency and remaining-risk information. Missing, failed and
NOT_RUN checks are not passes. Contract adoption, curator acceptance and
publication keep their separate authority and gates.

Port the current policy through live AGENTS and applicable existing LLM/llms,
plugin/skill, contribution and workplan guidance. The six specification holders
remain semantically in step, not byte-identical; preserve local sections.
Immutable published/vendored historical instruction copies keep their bytes
and provenance and are explicitly non-operative from current parent guidance.
Their older text never authorizes an agent merge. Earlier rounds' authorized
merges and dated receipts remain historical facts, not future permission.

## Current repository context

This is the public Jekyll website and browser-tool implementation. Normative
contracts and reviewed mappings live in FAIR-bioHeaders-Specification; type
repositories own type development. Historical website issues #15/#21 covered
builder expansion, #29 the mapping
explainer and #39 their coordination. The current reference and README record
delivered coverage; copied issue descriptions are not current blockers. Issue
#23 delivered the browser JavaScript lesson (closed 2026-10-20), which remains
at /metadata-viewer/ separately from the Node.js library guide.
The historical FHR-only prototype does not establish current support. Add profile
support through its linked contract/toolkit work, preserving
local-file privacy, typed metadata and separate parsed/valid/verified states.

## Schema additions and their own development cycle

A new optional field, structured alternative, enum value, constraint, required
field or changed meaning is a schema-contract change, even when motivated by a
UI, exporter, parser fix or documentation task. Identify it explicitly as a
**schema addition** or other contract change in its issue and PR. Supporting an
already adopted field in a consumer is implementation work, not a new field.

Schema additions have their own proposal, review, compatibility, versioning and
release cycle. Keep them separately reviewable from routine fixes, website work,
packaging and dependency updates; link dependent implementation PRs rather than
silently adopting a field downstream. Shared fields/objects and cross-type rules
belong in FAIR-bioHeaders-Specification; type-specific design starts in the owning
development repository and is coordinated into shared publication. Name affected
types, requiredness, semantics, mappings, serializers and conformance fixtures.

During active construction of FHP, FHT and FHGFF3, maintainers may iterate on draft
fields with lighter process and include coordinated schema/implementation work in
one clearly scoped PR. Record the proposal and compatibility impact in that PR;
this flexibility does not make every field adopted or supported. Preserve already
published contracts and cited versions, label draft behavior, and obtain joint
maintainer review before publication. FHR additions retain the separate cycle.
Do not apply draft flexibility to released FHP/FHGFF3 schemas retroactively.

Use the shared specification's `docs/SCHEMA-VERSIONS.md` and
`schemas/versions.json`: contract versions are per type, distinct from repository
release tags and biological resource versions. Additive changes that preserve all
valid values and meanings qualify for a minor increment; invalidating records or
changing meanings requires a major increment. Do not assign a new version merely
for implementing an existing contract. Never rewrite immutable releases, fixed
schema aliases or existing file-bound headers as incidental cleanup. Header edits
require checksum recomputation and may affect downstream parent links.

Check the adoption decision and released support before implementing a proposal;
an issue or PR's existence does not establish adoption. Structured vouchers
(FAIR-bioHeaders-Specification#139/#140) and mapping profiles (#56 in that same
repository) have their own review history. Implemented subsets do not establish
full profile or header-family support. The mapping page tracked in
fair-bioheaders.github.io#29 depends on approved profiles. Recheck these records
rather than relying on a copied description of their temporary status.

## Schema authority and repository roles

The October 14, 2026 maintainer decision separates per-type development from
shared final publication. `FAIR-bioHeaders-Specification` publishes the reviewed
schemas, shared core, version registry, vocabulary and release artifacts.
FHR-Specification, FHT-Specification, FHP-Specification and FHGFF3 are development
homes; compatibility files in the fresh FHR repository retain established raw
URLs. See the [migration record](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/issues/107).

Validate against the record's cited supported release, using its fixed w3id or
raw-tag alias. Raw-main means the current contract, with no v0.3 fallback;
unknown versions must not silently substitute another schema. A latest-schema
check is a separate explicit compatibility/migration operation. LinkML bindings
and offline caches follow the reviewed JSON contract, rather than becoming
independent authorities. Keep schemaVersion, software/repository release and
biological resource version distinct.

The family builder defaults to released FHR v0.6.0 (string schemaVersion 2.1),
with the pinned v0.4.0 releases, explicit legacy v0.3.1 and the historical
October 9 cache each on their own fixed snapshot.
Do not refresh a schema cache without updating its form, typed serialization,
fixtures and provenance in a dedicated schema-support change. Repository-link
cleanup must not rewrite existing embedded schema URLs/checksums or frozen
release snapshots. Never present the October 9 cache as validation of current
raw-main. See [the resource audit](docs/resource-audit.md).

Guidance for automated agents working in this repository. This is the project
website for FAIR BioHeaders, a trimmed Academic Pages / Minimal Mistakes Jekyll
site published by GitHub Pages from `main` at the repository root.

Start with `README.md`, `CONTRIBUTING.md`, and `docs/maintenance.md`. This file
records the non-obvious things that are easy to get wrong.

## Build and validate

For site, asset or browser behavior changes, run the relevant checks below; the
full sequence mirrors CI. For AGENTS.md-only edits, review guidance and links and
run `git diff --check`; rebuilding the site is unnecessary.

```sh
bundle install                  # install the committed Ruby lockfile
npm ci --ignore-scripts          # install the committed npm lockfile
npm run build:js                 # regenerate assets/js/main.min.js
BUNDLE_FROZEN=true JEKYLL_ENV=production bundle exec jekyll build --strict_front_matter
python3 scripts/check_site.py _site
python3 -m pip install 'jsonschema[format]==4.26.0' # native model reference tests only
python3 -m unittest discover -s scripts -p 'test_*.py'
node --test scripts/test_cite.mjs
npm run test:browser             # once: npx playwright install --with-deps chromium firefox webkit
```

After a deployment, `npm run test:deploy` smoke-checks the live homepage,
sitemap, robots policy, and feeds. Toolchain is pinned in `.ruby-version`
(Ruby 3.3.4) and `.nvmrc` (Node 24).

- **`_site` must be fresh before checks and Playwright.** Some checks (sitemap,
  browser) read rendered output; delete `_site` and rebuild after config or Sass
  changes, or stale files cause false failures. `test-results/` and
  `playwright-report/` are gitignored and excluded from the Jekyll build.
- **Accessibility and contrast are enforced.** `npm run test:browser` runs axe in
  light and dark themes and fails on any violation, including color contrast.
  Check new colors against the code and footer backgrounds in both themes. The
  Rouge syntax palette in `_sass/_syntax.scss` has dark overrides in
  `_project.scss`; extend both when adding token styles.

- **Host Ruby may be too old.** On macOS the system Ruby 2.6 cannot install this
  `Gemfile.lock`. Use the pinned Docker image from `docs/preview.md`
  (`jekyll/jekyll:pages@sha256:84c4382...`), which is verified to build the site.
- `_site/`, `vendor/`, `node_modules/`, `.sass-cache/`, and `.jekyll-cache/` are
  gitignored. Never commit `_site`.
- Build with `--strict_front_matter`; CI does, and front-matter typos should fail.

## Things that will bite you

- **The JavaScript bundle is committed and CI verifies it is reproducible.** After
  editing a bundle input listed in `package.json` (including `_main.js` and `cite.js`), run
  `npm run build:js`. CI runs `git diff --exit-code -- assets/js/main.min.js`; a
  stale bundle fails the build. Dependency bumps (including Dependabot PRs)
  also require regenerating this bundle. jQuery 4 removes `$.isArray` and
  `$.isFunction`; use `Array.isArray` and `typeof value === "function"` in
  vendored plugins rather than relying on removed helpers. `package.json` script order also matters.
  The unused `onchange` watcher was removed with its vulnerable dependency tree;
  use `npm run build:js` for source changes. `theme.js` loads separately and does
  not appear in the bundle inputs.
- **This is Jekyll 3.10 (GitHub Pages 233), not current Jekyll.** Liquid include
  parameters cannot contain bracket lookups. This fails to parse:
  `{% include reference.html reference=site.data.references[page.cite_key] %}`.
  Assign to a variable first, then pass it:
  `{% assign reference = site.data.references[page.cite_key] %}`.
- **`scripts/check_site.py` is the source of truth for metadata expectations.** It
  parses rendered HTML and fails on missing links, assets, `alt` text, SEO/social
  tags, structured data, citation microdata, and sitemap problems. When you add a
  new metadata requirement, add a check and a regression test in the same change.
- **JSON-LD must be valid JSON.** `check_site.py` parses every
  `<script type="application/ld+json">` block. Watch trailing commas in loops and
  always emit strings with the `jsonify` filter (a bare URL produces invalid JSON).
- **Bibliography data is authored once.** References in
  `_data/references.yml` render as Schema.org microdata, and `assets/js/cite.js`
  reads that microdata back into BibTeX. Do not add a separate `.bib` copy, and
  keep the Schema.org itemprop ↔ BibTeX field mapping in `_includes/reference.html`
  and `cite.js` in sync.
- **Citation identity changes move together.** Keep `_data/references.yml`,
  `scripts/check_site.py`, Node citation tests and resources browser expectations
  coordinated. Verify registered titles against primary records; preserve citation
  keys, version identifiers and historical receipts.
- **Element IDs must be unique per page.** Each reference uses its citation key as
  an `id`; the checker rejects duplicate IDs. Do not render the same reference twice on one page (for example, in both
  a list and a citation block).
- **Do not reintroduce removed things.** `check_site.py` fails on Google Fonts
  URLs, icon-font markup (`fa-*`, `fas`, `fab`, `academicons`, "font awesome"),
  Universal Analytics, `polyfill`, jQuery 1.12, and template demo text. Icons are
  CSS/hexagon accents and text, not an icon font.
- **`.nojekyll` must not be added.** It disables the Jekyll processing this site
  requires. Preserve the root `CNAME` containing `fhref.org` for branch-based
  Pages publishing, and keep `_config.yml` and production checks on that origin.
- **Preserve published URLs.** Publication `permalink`s are stable and indexed.
  Do not rename or restructure them without an explicit request.
- **The sitemap is allow-listed.** Use the current checker allow-list, including `/table-builder/`,
  and update sitemap/deployment checks together when adopting new public pages.
  Nonpublic utility pages use `sitemap: false` and `noindex`.
- **External links.** Lychee checks them weekly/on demand. DOI resolvers and
  iso.org return 403 to automated clients; these are excluded via `.lycheeignore`
  with a comment. Add exclusions there rather than removing real links.

## Content conventions

- Add publications as Markdown in `_publications/`. Front matter needs `title`,
  `collection: publications`, a stable `permalink`, `excerpt`, `date`, `venue`,
  `paperurl`, `doi`, `citation`, and a `cite_key` that matches a record in
  `_data/references.yml`. Add the key to `_data/reference_order.yml` if it should
  appear in the resources list. The publications ItemList is generated from
  `site.publications`, independently of this order file.
- A reference record needs either a `doi` or a `repository`; software/dataset
  records also carry `repository` and `license`; software records may carry
  `programming_language`. Repository entries need `purpose` and `status`
  (`Published`, `Draft`, or `Demo`). FAIR-bioHeaders-Nextflow is Published from v0.1.0 (FAIR-bioHeaders-Nextflow#21). Development
  entries in `_data/development.yml` use Development, with FHT Draft until its
  contract is released. Do not advertise the retired FHT converter as active.
  Keep registered citation titles separate from `resource_name` display labels;
  version DOI links must identify the exact release.
- Maintainer identities live in `_data/team.yml` and render as h-cards and Person
  JSON-LD. Do not invent social accounts, Wikidata IDs, or affiliations — use
  verified sources (ORCID, Crossref, the project's `CITATION.cff` files).
- Concept DOI metadata can change with releases. The FHR specification and
  converter concept records list publication year 2026 and both maintainers as
  creators in DataCite as checked on 2026-10-08; recheck before changing citations,
  and use version DOIs for reproducible release citations.
- Verify factual and citation claims against primary sources (Crossref, DataCite,
  ORCID, publisher pages) before adding them.
- Self-hosted font lives in `assets/fonts/public-sans`; keep font requests local.

## Presentation and metadata

- Preserve the repository overview table (Resource, Purpose, Status) alongside
  repository citation controls. New metadata must not hide names, purposes, or
  draft/demo status from readers. Avoid explaining implementation details in
  visitor-facing content.
- Keep the Zenodo community (`https://zenodo.org/communities/fh-/`) after GitHub
  in `_data/navigation.yml`, and linked from Resources and the footer.
- The fixed masthead and its inner wrap need opaque backgrounds in both themes;
  the masthead has automatic height and no ordinary bottom border. Preserve the
  gradient rule and article clearance. The brand hexagon uses `::after` because
  navigation underlines already use `::before`.
- Public Sans v2.001 has local Regular 400, SemiBold 600, ExtraBold 800, and Italic
  400 WOFF2 files. Keep `LICENSE.txt` and provenance with them; Markdown README
  files in assets can become unintended pages with the Pages plugin set.
- MathJax is optional: only boolean `math: true` emits `fhr:math` and the pinned
  3.2.2 jsDelivr script with verified SHA-384 integrity and anonymous CORS.
  When changing the script URL, recompute the digest from the actual CDN bytes
  and update the template and checker together. Ordinary pages must not load it; keep the privacy text
  aligned with actual requests.
- Escape values in HTML text/attributes with `escape`; use `jsonify` for JSON-LD.
  Dates in JSON-LD must be strings, not YAML year integers. `codeRepository`
  describes SoftwareSourceCode, not Dataset. Do not label abstract/summary pages
  as full-text URLs in scholarly metadata or promise search-engine indexing.
- Cite and Copy BibTeX must work with keyboard input, keep `aria-expanded` and
  `aria-controls` consistent, preserve author order/DOIs, and support clipboard
  failure. The Node parser tests do not prove browser interaction works.
- Current automation covers production builds, deterministic JS, Python site
  regressions (including the in-repo builder export round trips added 2026-11-19
  in `scripts/test_builder_roundtrip.py`), Node citation mapping,
  Chromium/Firefox/WebKit browser and accessibility checks (matrix and engine
  accommodations in `docs/maintenance.md` and
  `scripts/browser/engine-helpers.mjs`), and weekly/manual external links.
  Inspect changed views in a browser at desktop and 320px, in both themes, using
  keyboard navigation and reduced-motion preferences. Check Cite/Copy after
  citation changes. Do not claim those checks ran unless actually performed.
- Lychee resolves relative links against the production origin and excludes that
  origin; the offline checker owns local links. Exercise `workflow_dispatch`
  when editing Lychee configuration, since PR runs skip external checks. Keep
  exclusions narrow and documented; a passing run does not verify excluded URLs.

## Scope

Make focused changes that preserve published URLs and the project's metadata
guarantees. Avoid reintroducing unused template features. Update `docs/` and the
PR description when behavior or conventions change.

## Spacing and typography

`_sass/_project.scss` defines one vertical-rhythm scale (`$space-section`,
`$space-subhead`, `$space-block`, `$space-text`) applied to `.page__content`
direct sections and to the project/imagery blocks. Use it for new sections
rather than ad-hoc margins so the rhythm stays consistent across pages. Each
page has a single `h1` (`.page__title`); on the home page the hero tagline is a
`.project-intro__lead` paragraph, not a heading, so the `h1` remains the largest
element, including on mobile: stack the logo/title there so the title has room
without shrinking below the tagline. Keep heading levels in order (h2 for
sections, h3 for subsections).

## Biological imagery (issue #11)

The homepage has no author sidebar and uses `.page--home` for its full-width
composition. Keep the original `images/logo.png` beside the homepage h1 in
`.home-brand`, with its white backing in both themes; biological imagery and
the small navigation hexagon do not replace it. Keep the main h1 and metadata;
introductory and supporting headings
remain real headings. Image credits live in `_data/image_credits.yml`, rendered
beside the images, with detailed provenance in `docs/design.md` and per-image
license scope in `images/biology/LICENSE.txt`. Honeycomb derivatives are CC BY-SA
3.0, separately from the repository's project code licensing. Do not remove credits or
crop the eye micrograph's scale bar. Use local responsive WebP/JPEG pairs, explicit
dimensions, and meaningful alt text. Keep caption text outside hexagonal masks.
The main image is eager; the supporting image is lazy. Review artifacts under
`docs/design/` are excluded from deployment. Run browser/axe checks in both themes
and widths after changing layout or colors; `assets.spec.mjs` verifies decoding
and local responsive image selection.

Parallel browser checks need the current `scripts/preview.py` server (backlog
128); restart a stale reused server after editing it. Connection resets for
CSS/fonts/images can cause misleading layout failures. Browser layout checks
wait for the local font and reduced-motion rendering; axe waits for existing
keyboard initialization of code scrollers. Preserve those assertions when
adjusting test timing.

## DNA identity and interior imagery (issue #13)

The hexagon's primary meaning is the six-membered ring in all four DNA bases.
Thymine/cytosine have one such ring; adenine/guanine also have a fused five-membered
ring. Nature patterns support this molecular identity; they do not replace it.
Preserve the homepage `#why-the-hexagon` explanation and links from interior pages.
`nature-panel.html` renders different manifest-backed images on Publications
(insect eggs), Guide (tortoise scutes), and Resources (pineapple eyes). Keep full
frames, visible source/license credits, local 400/800px WebP/JPEG variants, and
intrinsic dimensions. Do not infer perfect hexagons or an unverified species.
These three panels are near the top and load eagerly; below-fold homepage imagery
remains lazy. The new egg/tortoise derivatives are CC BY-SA 2.0, pineapple CC BY-SA
4.0; retain their independent image licenses. Run image decode/credit checks and
axe/layout checks on all three pages in both themes and widths.

## Licensing policy

**Software (new project-owned code from March 2025 onward):** MPL-2.0 is the prospective
family policy for new project-owned contributions. Dates alone do not establish the rights
in existing material: for retained or historical material, determine status from file notices,
version history and documented provenance, not from a contribution's date. Preserve historical
USDA/public-domain or PDDL-era notices only where supported by documented provenance. This
repository's `LICENSE` preserves prior MIT grants and third-party terms and asserts no USDA
government-work status. Do not normalize old notices to the new license or "clean up" a
historical PDDL/public-domain line.

**Test datasets and generated databases:** ODbL-1.0 (Open Database License) for newly created
project-owned database collections where the project has authority to grant database rights.
Reference: <https://opendatacommons.org/licenses/odbl/>. Apply this guidance prospectively
to qualifying database collections, including test datasets and generated datasets.
An individual fixture, schema, snapshot archive or website asset is not automatically
a database, and its existing license does not change because it joins a collection.

**Database rights versus content rights:** ODbL licenses the structure, curation and
compilation of a database — not individual sequences, images, articles, books or other
constituent works within it. Document the applicable terms for each source's constituent
material separately. A database license grants only rights the project controls;
it does not grant new rights over third-party sequence data, NCBI-published records,
INSDC minimum-specification texts or other independently licensed contents. Preserve
their source permissions and any documented authorization rather than inferring rights.

**Mixed fixtures:** Distinguish (1) newly authored metadata headers and database schema,
(2) database compilation/organization structure, (3) original JavaScript/CSS/Sass code
(MPL-2.0), and (4) third-party or public-domain source payloads (e.g., NCBI assembly data,
public domain GBFF features, CC BY-SA 3.0 honeycomb derivatives). Do not apply a blanket
license to a mixed fixture that contradicts any component's terms.

**Preserved material:** Retain, where present, any documented USDA/public-domain notices,
previously distributed license permissions, third-party terms and immutable fixture bytes.
This repository asserts no USDA government-work status: do not import government-work claims
or USDA public-domain notices from companion repositories, and preserve such notices only
where this repository's own documented provenance supports them. Copying, converting,
annotating, packaging or generating derivatives from third-party material does not establish
ownership or authority to relicense it. Preserve released artifact bytes (conformance vectors,
example data, schema snapshots) as-is. Do not rewrite historical releases or silently
relicense upstream material. Keep README badges, package metadata and citation metadata
consistent.

**Biological imagery:** Image credits live in `_data/image_credits.yml` with detailed provenance
in `docs/design.md`; per-image license terms and versions (honeycomb, compound eye, insect eggs,
tortoise shell and pineapple derivatives) are authoritative in `images/biology/LICENSE.txt`.
These images retain their independent image licenses and are not governed by the project code
license.

**Uncertainty:** Where rights or ODbL applicability are uncertain, document the specific
question for maintainer disposition — do not invent permissions, ownership or legal
conclusions. Flag for review: derived data with unclear upstream authority, cross-jurisdictional
public-domain equivalence, and newly generated datasets built from mixed-license sources.

This guidance does not retroactively relicense existing artifacts or authorize edits to
LICENSE files, package declarations, published contracts, snapshots or fixture bytes.
Identify any proposed artifact-license change separately for maintainer disposition.

## FAIR BioHeaders table builder (issues #16/#15)

`/table-builder/` is a browser metadata builder: one form -> one typed record ->
validation against the selected supported schema snapshot -> readable table +
standalone HTML (with FHR and FHP microdata) + YAML metadata, with local downloads.
Support released FHR, FHP and FHGFF3 contracts through the linked family builder
issues and adopted contracts. FHT 1.0 support uses the released v0.7.0 contract, not the historical draft. Do not add uploads or persistence without explicit scope.

- The established FHR raw-main compatibility URL is
  `https://raw.githubusercontent.com/FAIR-bioHeaders/FHR-Specification/main/fhr.json`.
  `assets/schema/fhr.json` is a documented cache (see `docs/maintenance.md` for
  its retrieved commit/digest). Refresh schema support in a dedicated change; never present a stale copy as
  current-main validation. Released aliases use their separate fixed snapshot
  as described in the version-aware decision below.
- The standalone HTML microdata must keep round-tripping through the toolkit:
  FHR through the converter (`_html_value`/`_input_microdata` in
  FAIR-bioHeaders-Tools) and FHP through `bioheaders/fhp_microdata.py`,
  following the FHP binding in FHP-Specification `docs/FHP-MICRODATA.md`
  (the raw-main FHP schema itemtype, never the FHR itemtype).
  `table-builder.js` owns the record->table/microdata/YAML mapping; unit tests
  are in `scripts/test_table_builder.mjs` and browser tests in
  `scripts/browser/table-builder.spec.mjs`.
- `table-builder.js` loads only on that page (not bundled into `main.min.js`,
  like `theme.js`). It uses native Blob/object-URL downloads and revokes URLs on
  page hide; keep downloads exactly equal to the displayed source, mark output
  stale on edit, and never claim a checksum is verified or a file was saved.
- The page is indexable; keep `/table-builder/` in the sitemap allow-lists in
  `scripts/check_site.py` and `scripts/check_deployed.py`.

### Version-aware validation decision (2026-10-09)

The repository/raw-main copy remains canonical for development. Validation must
honor a record's cited schema version; versioned w3id aliases resolve to fixed
repository releases/revisions. A latest-schema check is explicit, never a silent
replacement for a cited version (FAIR-bioHeaders-Specification #44, #35, #54).

The legacy v0.3.1 selection uses
`assets/schema/fhr-v0.3.1.json`, verified byte-for-byte against the v0.3.1 tag at
commit `378b534dda9c1d759f25b4b32287172402492233` on 2026-10-09. SHA-256:
`e3d3843e1a1646e12495ccc9a615df94b7abe71b833c5f336c59444e0a49620a`.
The tag raw URL and that exact commit raw URL are also supported aliases.
Keep this released snapshot fixed when refreshing `assets/schema/fhr.json`.
The unit test pins its digest. Add separate snapshots and tests when supporting
new releases; do not route new version aliases to whichever schema is current.

Explicit raw-main selection validates the separately documented development
cache, not a live fetch or a promise that the cache is current main. The UI names
that snapshot in its result. Unsupported targets block downloads. All schema
files load locally; selecting a URL never causes arbitrary network requests.
The legacy v0.3.1 `schemaVersion` is numeric `1`; newer contracts use quoted
`MAJOR.MINOR` strings. Neither is the repository release tag.
HTML microdata retains the canonical itemtype for converter compatibility; its
`schema` property carries the selected record schema URL.

String values are always YAML double-quoted using JSON escapes. Real YAML 1.1
and 1.2 parser tests protect types and control characters. `yaml` is a dev-only
test dependency and must not be loaded by the browser. Numeric object controls
convert to numbers before validation. Error links use registered controls or
focusable group fieldsets; clear removed controls from the registry.

Field errors must join existing `aria-describedby` help references while invalid,
and only the error reference should be removed when validation clears. Apply
this to repeatable scalar controls as well as ordinary/nested inputs. Browser
regressions check computed accessible descriptions and corrected-input cleanup.
The converter round-trip in the PR validation notes is a local verification;
CI since 2026-11-19 re-reads the builder exports in-repo and re-validates the
reconstructions against the pinned snapshots
(`scripts/test_builder_roundtrip.py`), but does not run an installed converter.

### FHR v0.4.0 builder support (issue #15, first slice)

The default schema URL was `https://w3id.org/fair-bioheaders/fhr/v0.4.0` when this
slice shipped; the current default is the pinned v0.6.0 alias below, and v0.4.0
remains supported on its own frozen snapshot. The shared publication repository's
v0.4.0 raw-tag URL is its supported alias.
`assets/schema/fhr-v0.4.0.json` was verified byte-for-byte against release commit
`84c2f90ab0e97c81d8afbf33eafe80ebade7a009` on 2026-10-17. SHA-256:
`168a60467e3651dfdfe9855747f38257d5889bfcce6ec8661d9a378762a362dd`.
The existing validator covers the validation keywords used by this FHR snapshot;
the family extension also implements the FHGFF3 conditional validation keywords.
At this earlier slice FHT was deferred; current coverage is recorded below.

Schema selection sets the read-only schemaVersion from the cited release: string
`"2.0"` for v0.4.0, string `"2.1"` for v0.6.0, or numeric `1` for the legacy
contracts. Preserve entries when switching;
legacy validation follows its permissive nested-property policy rather than
dropping values or inventing stricter requirements.
GC is always a percentage: never guess that 0.42 means 42 percent. The frozen
legacy snapshots and example downloads remain unchanged.

### Current-release builder support: v0.6.0 (issue #15)

The builder's releases live in one `RELEASES` table in `assets/js/table-builder.js`:
each entry names its type, shared release tag, the `schemaVersion` it declares, the
local snapshot file and the citation aliases that select it. Selection is by exact
alias only — `selectRelease`/`selectSchema` return null for anything else, and a null
selection blocks export. Never route an unpinned alias to "the newest" snapshot.

Declared versions come from the shared registry, not from enum order: v0.6.0 is
FHR `"2.1"`, FHP `"1.2"`, FHGFF3 `"1.2"`; v0.4.0 is FHR `"2.0"`, FHP/FHGFF3 `"1.0"`;
v0.3.1 and the raw-main cache use numeric `1`. A unit test ties the table to the
pinned `scripts/schema-snapshots/versions-v0.6.0.json`.

Snapshots retrieved from tag `v0.6.0` (commit `0ae18b00ee4bd71ab2dc28bae706b0f9d195076b`)
on 2026-11-14, byte-identical to the `/specifications/` pins, and asserted so in tests:

- `fhr-v0.6.0.json`: `694ab5afaf8c3743eacf9e2aacb5551f7cbe37073b6f4afc3ae4a65b47f9d4df`
- `fhp-v0.6.0.json`: `92a0b3cbcfe69939ebfaac69f0c5958ce426c005873efe8d3e3eb0fc0dab6de5`
- `fhgff3-v0.6.0.json`: `1942be4cefc8b3a2537942c2252b45fbcef87a5532486e4fd0f5d4c540e0fbf9`

**v0.5.0, v0.4.1 and v0.4.2 are deliberately not pinned.** Citing them is an
unsupported target; adding them needs their own snapshots, fixtures and provenance.

Extension fields (shared `docs/FORMAT.md` R15) are drafted in a repeatable name/value
section. Read the key pattern from the cited snapshot's own `patternProperties` — do
not copy the regular expression into the form. Values are recorded as text; structured
object/list extension values are not editable in this builder and the page says so.
Extension fields belong to the **YAML export and the readable table only**: shared
`docs/MICRODATA.md` M5 keeps them out of microdata, and the released toolkit rejects a
page whose item carries an `x-` `itemprop`, so the standalone HTML omits them and names
the keys it left out. `additionalProperties: false` must only reject a key matched by
neither `properties` nor `patternProperties`, and `propertyNames` is implemented so a
record stating an older minor really is held to it (no `x-` key, no dotted BUSCO).

Dotted BUSCO dataset versions need no special form code: `completeness.lineageDataset`
takes its pattern from the cited snapshot, so `diptera_odb12.2` validates at `1.2` and
fails at `1.0`/`1.1` from the schema bytes.

No released v0.6.0 record states a dotted dataset, so
`scripts/fixtures/family-v0.6.0/dotted-lineage.fhp.yaml` is site-authored and labelled
as such; the other six files there are unmodified released examples with digests in that
directory's `README.md`. When updating this support, re-verify both against a reference
JSON Schema implementation and against the released toolkit, and record the toolkit
version and date — the converter round trip is a local procedure, not a CI step, until maintainers
pin a toolkit version into the website workflow; the in-repo export round-trip tripwire added
2026-11-19 (`scripts/test_builder_roundtrip.py`, see `docs/maintenance.md`) automates this
repository's own producer boundary only.

FHR v0.6.0 is byte-identical to the v0.5.0 FHR contract, but that is a verified fact
about two pins, not a licence to serve one for the other.

### Released family forms (issue #15)

The header-type selector enables FHR, FHP, FHGFF3 and released FHT. Type-specific
drafts are retained only in page memory. Switching clears previews/downloads;
never leak a previous profile's output into the selected profile. FHP and
FHGFF3 use string schemaVersion `"1.2"` at v0.6.0 (`"1.0"` at their frozen v0.4.0
snapshot), not the FHR `"2.1"`. Unknown targets
and cross-type targets block exports; selecting a URL makes no network request.
Committing a different pinned release rebuilds the form from that snapshot, because
vocabularies, patterns and extension-field availability are all read from its bytes.

FHP/FHGFF3 controls use an explicit section layout, with nested field types,
requiredness, descriptions and vocabularies taken from the released schemas.
Optional objects may be omitted entirely; their required subfields apply when
the object is populated. Array order and numeric zero survive generation.
These are producer-reported assertions, not sequence/BUSCO/GFF3 verification.

The v0.4.0 family schemas were retrieved from shared release v0.4.0 at commit
`84c2f90ab0e97c81d8afbf33eafe80ebade7a009` on 2026-10-17. SHA-256:

- `fhp-v0.4.0.json`: `e3f8f45260b833f931644e87ff7530cb9b4151e67094023dd96edde9a1d90366`
- `fhgff3-v0.4.0.json`: `f89635f252f6e204944de99e6c40bad1b0c9b37af5108fce05ee63f6dfd40bbd`

The browser validator covers the keywords in these snapshots, including
`allOf`, `not`, `contains`/`minContains`, `if`/`then` and `const`, plus
`patternProperties` and `propertyNames` from the v0.5.0-and-later contracts. Regression
fixtures under `scripts/fixtures/family-v0.4.0` are unmodified released examples
from that same tag; verify them and the validator against a reference JSON
Schema implementation when updating support. Avoid general JSON Schema claims.

FHR HTML retains its established microdata binding. FHP HTML carries the typed
FHP binding (FHP-Specification `docs/FHP-MICRODATA.md`): the raw-main FHP schema
itemtype, never the FHR itemtype, with reader round trips checked against
`bioheaders/fhp_microdata.py` in FAIR-bioHeaders-Tools. FHGFF3 HTML carries its own experimental H1–H8 typed binding and a readable
table; its separate YAML retains extension fields excluded by M5. Do not emit one
type's microdata for another header type. These exports are metadata documents
and do not embed headers into sequence files.

## Family terminology and browser-only boundaries

Use FAIR BioHeaders as the project name and explain FH* as the collective
shorthand; FHR specifically names the reference-genome header. The family-language
audit is tracked in #32. Preserve historical paper/registered DOI titles,
executable names, citation keys, schema URLs and vocabulary identifiers. Describe
each type's verified release and implementation status separately. The current
builder's supported released profiles do not establish support for every family type.

For metadata viewers/builders, local selection keeps data in the browser. Do not
upload files, persist their contents or automatically fetch schema, parent or
metadata URLs. Any future remote loading needs explicitly scoped, user-initiated
behavior. Render untrusted values as text and distinguish parsed, schema-valid,
file-verified and parent-verified results. Reuse reviewed readers instead of
implementing a second independent family parser.

`package.json`'s `uglify` script lists the actual bundle inputs. Changes to those
inputs require `npm run build:js` and the reproducibility check; standalone scripts
such as `theme.js` and `table-builder.js` are not bundle inputs. Test their own
behavior and page-loading scope rather than adding them to the bundle. Keep the
schema-authority/version-selection section as the governing rule; repeated
builder details describe its supported snapshots, not another schema policy.

## Current schema reference and builder coverage

The four header reference pages use generated inventories from byte-pinned schemas
in `scripts/schema-snapshots/`. Never hand-edit generated fragments or pinned
contracts. Run `python3 scripts/schema_fields.py --check`; see
[the refresh procedure](docs/schema-reference.md).

Current support is FHR 2.1, FHP 1.2 and FHGFF3 1.2 at shared v0.6.0, plus released
FHT 1.0 at shared v0.7.0. All four have forms. FHGFF3 HTML uses its own experimental
binding; FHT HTML uses the released typed binding. Extension fields stay out of
microdata under M5. The published Python toolkit 0.13.1 reads the FHT exports.
FHGM model 0.1 was published separately in shared v0.8.0. It is a native record
contract inside FHGFF3, not a fifth header. The explicitly authorized /fhgm-builder/
edits native records using assets/schema/fhgm-0.1.json, separately from header
selection. Its exports are record JSON/YAML, a readable table without FHGM
microdata, and an x-fhgm-models insertion snippet. It checks the pinned record
structure only: no carrier, feature, predecessor, integrity or biology verdict.
Keep its native pattern adapter and minProperties coverage in step with the
actual schema, preserve bytes/provenance, and never auto-fetch entered URLs.
No automatic support in native libraries follows.

Earlier builder snapshot sections document their own frozen snapshots;
statements that FHT is deferred or FHGFF3 lacks microdata describe those earlier
slices and do not override this current coverage. The native FHGM logical w3id
identifier is not a claim that its external alias registration is complete.
Keep every frozen example, contract and provenance byte unchanged during cleanup.
New indexable routes require both sitemap allowlists and their regression tests.

## Metadata viewer (issue #23)

`/metadata-viewer/` is independent of the table builder. The initial draft reads
bounded JSON metadata only; no shared JavaScript reader or container parser is
claimed shipped. See `docs/metadata-viewer.md` for adapter semantics, example
provenance and the draft custom-element API. Never equate a recognized schema
identity or parsed JSON with schema validity or file/parent verification.

Keep all values as text, enforce file/complexity/numeric limits, clear stale
records on error/replacement, and preserve the pending-read cancellation token.
No upload, persistence, automatic URL resolution or arbitrary schema fetching.
Examples are local and fetched on deliberate button action. Keep the page in
both sitemap allow-lists and deploy fixtures; controls stay disabled without JS.
Add the viewer's Node test to CI and test populated/error/clear/no-JS views,
keyboard scrolling, local-only requests, both themes and narrow screens. #23 delivered
the JavaScript teaching page for FHR JSON and HTML microdata examples (closed
2026-10-20; the guide ships on the site).
The October 20 maintainer correction removes JBrowse integration, sequence-file
parsing and a released library as acceptance gates for #23. Preserve the stable
/metadata-viewer/ URL. The typed-span teaching helper is deliberately limited to
the authored layout, not a general HTML parser; keep runnable JSON/microdata
examples, extraction/query/edit/serialization code and scope/type tests together.

The viewer page doubles as the public JavaScript integration guide. Keep
`_includes/metadata-embed.html` as the single source for its escaped snippet and
standalone noindex example. Test the snippet outside the site theme using only
the component script/CSS and public `json` property. Underflow checks must use
original numeric tokens; expanded JSON Pointer budgets must be checked before
allocating paths, not merely after JSON input size/depth checks.

## Deposition and archival

The authoritative federation-wide strategy is
[`docs/DEPOSITION-STRATEGY.md`](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/blob/66b935c78c26778ef8c0115ee931e78733346872/docs/DEPOSITION-STRATEGY.md)
in FAIR-bioHeaders-Specification. K-REx is first choice for white papers,
technical reports and grey literature; CaltechDATA is the proposed primary
destination for microPublication-linked genomic datasets; Zenodo archives
versioned software/specification releases and standalone reusable datasets; books
remain in the separate Fulcrum lane.

For this repository: this site is continuous publication through GitHub Pages. Use version DOIs for reproducible releases; a whole-site snapshot is optional per milestone. Do not present planned deposits as published.

Distinguish proposed destination, prepared draft, uploaded files, published record
and accepted community membership. Preserve historical releases, permissions and
third-party notices. MPL-2.0 applies to applicable software contributions; ODbL
is project policy for appropriate newly generated project-owned
datasets/databases, while individual fixtures, schemas and snapshots are not
automatically databases. Neither software nor database policy automatically
determines a report's prose license or relicenses third-party material. This
guidance authorizes no deposit, DOI reservation/registration, publication or
external account change. Track operational routing in FAIR-bioHeaders/FAIR-bioHeaders-Specification#311 and the Zenodo ledger
in FAIR-bioHeaders/FAIR-bioHeaders-Specification#299.

## Start here

- Repository role and boundaries: see the federation repository context table below.
- Authoritative context: [`docs/REPOSITORY-CONTEXT.md`](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/blob/eba27b722b68d9adf3aac27aa0aad9fe1907d086/docs/REPOSITORY-CONTEXT.md).
- Agent merge policy and human overrides: [`docs/AGENT-MERGE-POLICY.md`](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/blob/eba27b722b68d9adf3aac27aa0aad9fe1907d086/docs/AGENT-MERGE-POLICY.md).
- Project routing and completion: [`docs/PROJECT-ROUTING.md`](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/blob/eba27b722b68d9adf3aac27aa0aad9fe1907d086/docs/PROJECT-ROUTING.md).
- Deposition strategy: [`docs/DEPOSITION-STRATEGY.md`](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/blob/66b935c78c26778ef8c0115ee931e78733346872/docs/DEPOSITION-STRATEGY.md).
- Owning project/tracker: check the live board and latest operative tracker; do not hardcode progress.
- Version and release authority: Specification owns shared contracts; repository releases are separate from contract versions.
- Acceptance, preservation, publication and deployment are separate gates.

Operational checks: verify remotes and default branches; inspect active ownership and open PRs; use isolated worktrees; missing local files do not prove remote absence; prefer content-addressed/API evidence after pushes; empty measurements and failed commands are not passes; merged, installed, released, archived and deployed are separate states; verify author/committer identity; preserve dirty, active, unknown-owner and unique-history work during cleanup; historical names may redirect, so verify before calling them deleted.

` + "\n"
## Federation repository context

Source of truth: [`docs/REPOSITORY-CONTEXT.md`](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/blob/e88002f1344d740f9c1dabc49d6f135e647ede1e/docs/REPOSITORY-CONTEXT.md) in FAIR-bioHeaders-Specification (commit `e88002f1`). Embedded copies are routing maps, not proof of implementation, adoption, release, publication or deployment. Update deliberately from the source and record the source commit; comparisons across repositories are advisory. The Java row below was locally updated for the 2026-12-18 reactivation; re-check remote state before acting on it.

| Repository / group | Purpose and owned responsibilities | Boundaries and handoffs |
| --- | --- | --- |
| [FAIR-bioHeaders-Specification](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification) | Publication authority for adopted FH* contracts, shared core, format rules, version registry, mappings, examples and conformance. | Type repositories develop; shared publication happens here. Consumer implementation does not authorize schema changes. Frozen releases are immutable. |
| [FHR-Specification](https://github.com/FAIR-bioHeaders/FHR-Specification), [FHP-Specification](https://github.com/FAIR-bioHeaders/FHP-Specification), [FHT-Specification](https://github.com/FAIR-bioHeaders/FHT-Specification), [FHGFF3](https://github.com/FAIR-bioHeaders/FHGFF3), [FHGM-Specification](https://github.com/FAIR-bioHeaders/FHGM-Specification) | Type development for FHR, FHP, FHT, FHGFF3 and native FHGM metadata. | Released contracts publish in Specification. FHGFF3 inherited tree has separate provenance/reuse restrictions. Native FHGM is distinct from an FHGFF3 header. |
| [FAIR-bioHeaders-Tools](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools) | Shared Rust core, CLI, assessment, bundled schemas, nf-core modules, Claude plugin and Galaxy wrappers; ships the shared engine as the published npm package `@fair-bioheaders/core` for WebAssembly consumers. | Owns shared core, not contracts. Python/R/Julia/Perl consume the shared core through their bindings; Tools-JavaScript consumes the same engine through the published `@fair-bioheaders/core` WebAssembly package. Galaxy wrappers are transitional. Does not imply all bindings exist. |
| [FAIR-bioHeaders-Tools-Python](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Python), [FAIR-bioHeaders-Tools-R](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-R), [FAIR-bioHeaders-Tools-Julia](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Julia), [FAIR-bioHeaders-Tools-Perl](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Perl) | Language wrappers/consumers at documented readiness; Tools-Python also owns the current Python toolkit and migration bridge. | Consume the shared core according to accepted bindings. Preserve supported subsets, precision limits and unsupported cases. Use native tooling; no hidden runtimes. |
| [FAIR-bioHeaders-Tools-JavaScript](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-JavaScript) | Node.js library around the shared Rust engine, installed from npm as the exact-pinned `@fair-bioheaders/core` WebAssembly package; provides asynchronous reading, validation, checksum verification and stripping. | Consumes the engine through WebAssembly, not native linking or the C ABI. Owns its supported subset and conformance status; the rule-V7 draft lane, FHGM model checks and C3 parent-link check remain separately staged in JavaScript. The `fair-bioheaders` wrapper itself is not published to npm. |
| [FAIR-bioHeaders-Nextflow](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Nextflow) | Workflow composition, modules and pinned dependencies. | Does not own contracts or silently inherit all toolkit capabilities. |
| [FAIR-bioHeader-Tools-Janeway-Plugin](https://github.com/FAIR-bioHeaders/FAIR-bioHeader-Tools-Janeway-Plugin) | Planned Janeway integration and submission verification. | Scaffold only; no endorsement. Reuse shared verification/export logic. |
| [gff3-validator](https://github.com/FAIR-bioHeaders/gff3-validator) | GFF3 syntax, structure, SO and biology validation. | Separate from FH* header-schema validity, exact-file integrity and parent links. |
| [fair-bioheaders.github.io](https://github.com/FAIR-bioHeaders/fair-bioheaders.github.io) | Public explanations, discovery, browser interfaces and deployment. | Not normative contract authority. Do not present candidates as implemented or released. |
| [FHR-Citation](https://github.com/FAIR-bioHeaders/FHR-Citation) | Citation records and guidance. | Does not define contracts. Preserve registered identities and historical permissions. |
| [.github](https://github.com/FAIR-bioHeaders/.github) | Organization profile and organization-level context. | Not automatically inherited by other checkouts. |
| [FAIR-bioHeaders-Tools-Java](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-Java) | Java library and CLI in active development (reactivated 2026-12-18); unchanged default historical reader plus an opt-in shared Rust engine FASTA verification slice through its Chicory WebAssembly host. | Migrating to the shared Rust engine through WebAssembly and Chicory; verify Java integration and Maven publication separately. Not a competing Java engine and no JNI. Preserves the historical archival snapshot/DOI separately; no new release or Maven Central publication is claimed. |

Excluded: [bioconda-recipes](https://github.com/FAIR-bioHeaders/bioconda-recipes) is an upstream fork and does not receive federation policy merely because the fork exists.

Cross-cutting: this table is a routing map, not proof of implementation, adoption, release, publication or deployment. Source merge, installed behavior, publication, production compatibility and human acceptance are separate gates. MP-4 freezes, Q3b boundaries and the stopped Fulcrum book lane are not reopened by this documentation work. Deposition policy stays in `docs/DEPOSITION-STRATEGY.md`.

` + "\n"
## Agent merge policy and project routing

Attribution: every agent-authored GitHub comment, review, inline comment and reply must identify `Agent: <actual model> | Family: <actual family>`. Do not invent identities or families. Apply prospectively.

Default merge gates: cross-family approval; current-head green CI; all reviews dispositioned; scope, protections and verification. Same-family reviews are useful but do not satisfy cross-family approval. Pending, failed, cancelled or `NOT_RUN` checks are not passes. Human overrides must be explicit, attributable and recorded; a general request to finish work is not an override. Preserve protections and never fabricate receipts or proxies.

Project routing and completion: see [`docs/PROJECT-ROUTING.md`](https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/blob/eba27b722b68d9adf3aac27aa0aad9fe1907d086/docs/PROJECT-ROUTING.md). A Done column alone is insufficient; verify external/human/publication requirements and preserve history. Do not waive acceptance silently.

` + "\n"
## Issue, project and code-review behavior

### Issues and the connected project

- Add every issue you work on to the connected project (project #9, "FAIR
  BioHeaders — 2026 refresh") and set `Status` to `In Progress` when work starts.
- Keep `Status` current as the work moves (`Todo`, `In Progress`, `Blocked`,
  `Blocked - In Progress`, `Done`), and set `Outcome` when it closes.
- Link every PR to its issue (`Closes #N` or `Refs #N`). Do not do unreported work.
- After each work run (implementation, tests, review pass), post a status comment
  on the issue or PR: what changed, checks run and results, commit/PR links,
  blockers, and the next action. Do not rely on chat history.

### Code review on a PR

When a PR receives code review (human or model):

1. Read the overall review and every inline comment before changing anything.
2. Make each fix in a **new commit**. Do not amend or force-push over reviewed
   commits; if a rebase is required, cite the new head in the replies.
3. Reply to each inline finding with the fix and the relevant commit hash.
4. Resolve that inline comment/thread.
5. After all findings are handled, post an overall reply to the review
   summarizing each finding's disposition and the commits.
6. Treat optional suggestions as required unless they are genuinely out of
   scope; state why and link a follow-up issue.

Agents never merge or push directly to the default branch. Humans merge;
adoption and publication keep their separate gates.
