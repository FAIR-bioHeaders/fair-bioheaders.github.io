import { test, expect } from '@playwright/test';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import path from 'node:path';

// /mappings/ renders the pinned mapping v1 surface (issue #29). The page is generated
// from scripts/mapping-snapshots/ bytes, so the assertions compare the rendered digest
// with the pin rather than trusting the wording, and they guard the status language the
// withheld "official" label and the recorded scope require.
const INVENTORY = 'assembly-dcmi.yml';
const MATRIX = 'profile-status.yml';

function snapshot(file) {
  return path.join(process.cwd(), 'scripts', 'mapping-snapshots', file);
}

function digest(file) {
  return createHash('sha256').update(readFileSync(snapshot(file))).digest('hex');
}

function provenance() {
  return JSON.parse(readFileSync(snapshot('provenance.json'), 'utf8'));
}

// Minimal scans of the pinned YAML, matching this suite's existing posture of
// reading pin bytes as the source of truth: top-level `key: value` scalars,
// and the two-space-indented row names with their `status:` per block.
function topScalar(text, key) {
  const m = text.match(new RegExp(`^${key}:\\s*(.+)$`, 'm'));
  return m ? m[1].trim().replace(/^'|'$/g, '') : null;
}

function blockStatuses(text, section) {
  const start = text.indexOf(`\n${section}:`);
  if (start < 0) throw new Error(`pinned matrix has no ${section} section`);
  const body = text.slice(start + section.length + 2);
  const stop = body.search(/^\S/m);
  const scoped = stop < 0 ? body : body.slice(0, stop);
  const out = {};
  const rowRe = /^ {2}([^\s:][^:]*):$/gm;
  let m;
  while ((m = rowRe.exec(scoped)) !== null) {
    const rest = scoped.slice(m.index + m[0].length);
    const status = rest.match(/^ {4}status:\s*(.+)$/m);
    out[m[1].trim()] = status ? status[1].trim() : null;
  }
  return out;
}

async function openPage(page, url) {
  await page.goto(url);
  await page.evaluate(async () => {
    await document.fonts.load('400 16px "Public Sans"');
    await document.fonts.ready;
  });
}

test('the crosswalk is the rendering of the pinned bytes', async ({ page }) => {
  await openPage(page, '/mappings/');
  const provenance = page.locator('.reference-provenance');
  await expect(provenance.first()).toHaveAttribute('data-mapping-sha256', digest(INVENTORY));
  await expect(provenance.first()).toHaveAttribute('data-mapping-profile-version',
    topScalar(readFileSync(snapshot(INVENTORY), 'utf8'), 'profile_version'));
  await expect(page.locator('#main')).toContainText(digest(MATRIX).slice(0, 12));
});

test('every FHR root field and context key is listed once, with its disposition', async ({ page }) => {
  await openPage(page, '/mappings/');
  await expect(page.locator('#root-fields .field-table tbody tr')).toHaveCount(24);
  const projected = await page.locator('#root-fields .field-table tbody tr').filter({ hasText: 'Conditional' }).count();
  const held = await page.locator('#root-fields .field-table tbody tr')
    .filter({ hasText: 'Not projected by mapping v1' }).count();
  expect(projected).toBe(9);
  expect(held).toBe(15);
  // The wording is the inventory's own: a field is not projected by this surface.
  await expect(page.locator('#main')).not.toContainText('unmap');
  for (const field of ['genome', 'metadataAuthor', 'checksum', 'seqcol_id', 'vitalStats']) {
    await expect(page.locator(`#root-fields code:text-is("${field}")`)).toHaveCount(1);
  }
  await expect(page.locator('#context-keys .field-table tbody tr')).toHaveCount(4);
  await expect(page.locator('#context-keys')).toContainText('not FHR fields');
});

test('planned targets are not presented as available', async ({ page }) => {
  // Expectations come from the pinned matrix and its provenance declaration,
  // never from re-hardcoded numbers: re-pinning upstream shifts the page and
  // this suite with it, and only a semantics change (a row claiming more than
  // its pinned status allows) fails.
  const matrixText = readFileSync(snapshot(MATRIX), 'utf8');
  const targets = blockStatuses(matrixText, 'targets');
  const headerTypes = blockStatuses(matrixText, 'header_types');
  expect(Object.keys(targets).sort()).toEqual([...provenance().expectedMatrixTargets].sort());
  await openPage(page, '/mappings/');
  const rows = page.locator('#target-status .field-table tbody tr');
  await expect(rows).toHaveCount(Object.keys(targets).length);
  for (const [name, status] of Object.entries(targets)) {
    const row = rows.filter({ has: page.locator(`th:text-is("${name}")`) });
    await expect(row).toHaveCount(1);
    // Every row's rendered status cell must speak its pinned status kind.
    // 'planned' and 'deferred' rows must never read as available support.
    if (status === 'planned' || status === 'deferred') {
      await expect(row).toContainText(/Planned: no v1 surface exists|Deferred to a separate follow-up/);
    }
    if (status === 'adoption-pending') {
      // the NPP slice must present exactly what its pinned bytes say: the
      // candidate version, a null decision rendered as null (never a link),
      // the historical-only framing of the earlier acceptance, and the open
      // Q3b production-verification limitation.
      await expect(row).toContainText('Adoption pending: corrected bytes landed');
      await expect(row).toContainText('awaiting its own dated artifact-specific acceptance');
      await expect(row.locator('th')).toContainText('npp');
      await expect(row).toContainText(topScalar(readFileSync(snapshot('npp-fhr-publication.yml'), 'utf8'), 'profile_version'));
      await expect(row.locator('code', { hasText: /^null$/ })).toHaveCount(1);
      await expect(row).toContainText('HISTORICAL, that version only');
      await expect(row.locator('a[href$="null"]')).toHaveCount(0);
    }
    if (status === 'adopted-foundation') {
      await expect(row).toContainText('Adopted foundation');
      await expect(row).toContainText('official label withheld');
    }
    if (status === 'deferred') {
      await expect(row).toContainText('Deferred to a separate follow-up');
    }
  }
  await expect(page.locator('#target-status')).toContainText('never available support');
  // Q3b is stated as an open production-verification limitation on the page.
  await expect(page.locator('#target-status')).toContainText('Q3b');
  await expect(page.locator('#target-status')).toContainText('remains');
  // Coverage by type mirrors the pinned header_types statuses exactly.
  const types = page.locator('#type-status .field-table tbody tr');
  await expect(types).toHaveCount(Object.keys(headerTypes).length);
  const typeWording = {
    'adopted-foundation': 'Covered by the adopted v1 foundation',
    'draft-fixture': 'Covered by the v1 assembly inventory',
    'not-yet-profiled': 'Not profiled',
    'deferred': 'Deferred to its own follow-up',
    'blocked': 'Blocked on its contract',
  };
  for (const [name, status] of Object.entries(headerTypes)) {
    const row = types.filter({ has: page.locator(`th:text-is("${name}")`) });
    await expect(row).toHaveCount(1);
    expect(typeWording[status], `pinned type status ${status} has no wording branch`).toBeTruthy();
    await expect(row).toContainText(typeWording[status]);
  }
  // The contract-vs-mapping distinction: FHT's published type contract must
  // not be conflated with its deferred mapping (issue-review P3 finding).
  await expect(page.locator('#type-status')).toContainText('FHT 1.0 is published');
  await expect(types.filter({ has: page.locator('th:text-is("FHT")') })).toContainText('Deferred');
});

test('the adoption state is stated and the withheld claims are absent', async ({ page }) => {
  await openPage(page, '/mappings/');
  const adoption = page.locator('#adoption');
  await expect(adoption).toContainText('correct-but-not-final');
  await expect(adoption).toContainText('withheld');
  const text = (await page.locator('#main').innerText()).toLowerCase();
  for (const claim of ['official guidance', 'official mapping', 'this page exports', 'deposit-ready output']) {
    expect(text).not.toContain(claim);
  }
  // The upstream label is quoted as it stands rather than silently restated:
  // the expectation reads the pinned inventory, so a re-pin moves it honestly.
  const inventoryStatus = topScalar(readFileSync(snapshot(INVENTORY), 'utf8'), 'status');
  expect(inventoryStatus).toBeTruthy();
  await expect(adoption).toContainText(`status: ${inventoryStatus}`);
  await expect(adoption).toContainText(topScalar(readFileSync(snapshot(INVENTORY), 'utf8'), 'profile_version'));
  await expect(adoption).toContainText(provenance().runtimeExporter.toolkitVersion);
  await expect(adoption).toContainText('export-dcmi CLI');
  await expect(adoption).not.toContainText('ships anywhere else yet');
});

test('the worked example is reproduced verbatim and reports its own losses', async ({ page }) => {
  await openPage(page, '/mappings/');
  const pinned = readFileSync(path.join(process.cwd(), 'scripts', 'mapping-snapshots', 'qualified-dc.ttl'), 'utf8');
  const graph = page.locator('#example-qualified-dc-ttl pre');
  await expect(graph).toContainText('dcterms:conformsTo <https://w3id.org/fair-bioheaders/fhr/v0.4.0>');
  // Whitespace-insensitive equality: the file is reproduced unchanged, and escaped, so
  // nothing inside the fixture can execute on this site.
  expect((await graph.innerText()).replace(/\s+/g, ' ').trim()).toBe(pinned.replace(/\s+/g, ' ').trim());
  await expect(graph.locator('script, iframe, object, [src]')).toHaveCount(0);
  const report = page.locator('#example-report');
  await expect(report).toContainText('root fields not projected (15)');
  await expect(report).toContainText('not-assessed');
  await expect(report).toContainText('never silently prefer source or context');
  await expect(report).toContainText('retain source.json and context.json');
  // The two subjects keep separate creators and separate dates; nothing was merged.
  await expect(page.locator('#example-context-json pre')).toContainText('"publicationDate": "2026-02-02"');
});

test('the crosswalk works without JavaScript', async ({ browser, baseURL }) => {
  const context = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 1280, height: 900 } });
  const page = await context.newPage();
  await page.goto(baseURL + '/mappings/');
  await expect(page.locator('#root-fields .field-table tbody tr')).toHaveCount(24);
  await expect(page.locator('#target-status .field-table tbody tr'))
    .toHaveCount(Object.keys(blockStatuses(readFileSync(snapshot(MATRIX), 'utf8'), 'targets')).length);
  await expect(page.locator('#adoption')).toBeVisible();
  await context.close();
});

test('every scroll region is keyboard reachable and named, and jumps resolve', async ({ page }) => {
  await openPage(page, '/mappings/');
  const regions = page.locator('.field-table');
  const count = await regions.count();
  expect(count).toBeGreaterThanOrEqual(4);
  for (let index = 0; index < count; index += 1) {
    const region = regions.nth(index);
    await expect(region).toHaveAttribute('role', 'region');
    await expect(region).toHaveAttribute('tabindex', '0');
    await expect(region).toHaveAttribute('aria-label', /.+/);
    await expect(region.locator('caption')).toHaveCount(1);
    await expect(region.locator('th').first()).toHaveAttribute('scope', 'col');
  }
  // The heading anchors the in-page sections really exist.
  for (const id of ['root-fields', 'context-keys', 'target-status', 'type-status', 'worked-example', 'adoption']) {
    await expect(page.locator(`#${id}`)).toHaveCount(1);
  }
});

test('the page links the pinned upstream artifacts and no invented alias', async ({ page }) => {
  await openPage(page, '/mappings/');
  const commit = provenance().files[INVENTORY].commit;
  expect(commit).toMatch(/^[0-9a-f]{40}$/);
  for (const [, meta] of Object.entries(provenance().files)) expect(meta.commit).toBe(commit);
  await expect(page.locator(`a[href*="/FAIR-bioHeaders-Specification/blob/${commit}/mappings/proposals/assembly-dcmi.yml"]`)).toHaveCount(1);
  await expect(page.locator(`a[href*="/FAIR-bioHeaders-Specification/blob/${commit}/mappings/proposals/profile-status.yml"]`)).toHaveCount(1);
  await expect(page.locator('a[href*="/mappings/proposals/assembly-export-context.schema.json"]')).toHaveCount(1);
  // The NPP slice is pinned and linked at the same authoritative commit, with
  // its pending-adoption provenance on the page.
  await expect(page.locator(`a[href*="/FAIR-bioHeaders-Specification/blob/${commit}/mappings/proposals/npp-fhr-publication.yml"]`)).toHaveCount(1);
  await expect(page.locator('#target-status')).toContainText('HISTORICAL, that version only');
  await expect(page.locator('#target-status')).toContainText('adoption_decision');
  // FHT and FHGM have no released contract, so no fixed alias may appear for them.
  await expect(page.locator('a[href^="https://w3id.org/fair-bioheaders/fht"]')).toHaveCount(0);
  await expect(page.locator('a[href^="https://w3id.org/fair-bioheaders/fhgm"]')).toHaveCount(0);
});

test('the mappings entry is reachable from the specifications menu', async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 900 });
  await openPage(page, '/specifications/');
  const group = page.locator('.masthead__menu-item--group:has(a[href="/specifications/"])');
  await group.locator('.nav-dropdown-toggle').click();
  await expect(group.locator('.nav-dropdown a[href="/mappings/"]')).toBeVisible();
  await group.locator('.nav-dropdown a[href="/mappings/"]').click();
  await expect(page).toHaveURL(/\/mappings\/$/);
  await expect(group).toHaveClass(/is-current/);
});

test('metadata-only source reference preserves roles and evidence boundaries', async ({ page }) => {
  await openPage(page, '/mappings/');
  const main = page.locator('#main');
  for (const value of [
    'GCF_000001215.4', 'Release 6 plus ISO1 MT', '2014-08-01',
    'The FlyBase Consortium/Berkeley Drosophila Genome Project/Celera Genomics',
    '2026-11-16', '3,681 bytes', 'metadata snapshot',
    'not an inferred assembly creator list', 'No sequence was obtained',
    'no exact file checksum, SeqCol digest or verified parent-file identity',
    'not a complete FHR header or export-context input',
    'does not archive the assembly or guarantee future persistence'
  ]) {
    await expect(main).toContainText(value, { useInnerText: true });
  }
  const base = 'https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/blob/1a0792e6f8db1b73959999d30f5e6575b982cbfc/tests/fixtures/mapping-reference/';
  for (const file of ['README.md', 'reference.json', 'ncbi-response.json']) {
    await expect(main.locator('a[href="' + base + file + '"]')).toHaveCount(1);
  }
});
