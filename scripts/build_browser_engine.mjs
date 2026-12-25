// Pages builds from Git. Copy just the public browser entry's static graph, the
// compatible core and their notices. No bundler or upstream source transformations.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { ENGINE_PIN } from 'fair-bioheaders/browser';

const require = createRequire(import.meta.url);
const root = fileURLToPath(new URL('../', import.meta.url));
const lock = require('../package-lock.json').packages;
const revision = '8c435ad3d2eb04861faf7150b544bb5e996310b9';
const output = join(root, 'assets/metadata', revision.slice(0, 8));
const check = process.argv.includes('--check');
const wrapper = dirname(require.resolve('fair-bioheaders/browser'));
const core = dirname(require.resolve('@fair-bioheaders/core'));
const sha = bytes => createHash('sha256').update(bytes).digest('hex');
assert.equal(lock['node_modules/fair-bioheaders'].resolved,
  'https://codeload.github.com/FAIR-bioHeaders/FAIR-bioHeaders-Tools-JavaScript/tar.gz/' + revision);
assert.equal(require('@fair-bioheaders/core/package.json').version, ENGINE_PIN.version);
assert.equal(lock['node_modules/@fair-bioheaders/core'].version, ENGINE_PIN.version);
for (const name of ['fair-bioheaders', '@fair-bioheaders/core']) {
  assert.match(lock['node_modules/' + name].integrity, /^sha512-/);
}

const assets = new Map();
for (const name of ['browser.js', 'engine.js', 'errors.js', 'metadata.js', 'report.js']) {
  assets.set(name, readFileSync(join(wrapper, name)));
}
assets.set('wrapper-LICENSE.txt', readFileSync(join(wrapper, '../LICENSE')));
assets.set('core-LICENSE.txt', readFileSync(join(core, 'LICENSE')));
for (const name of ['index.js', 'fhcore.wasm', 'CPYTHON-3.13.16-LICENSE.txt',
  'THIRD-PARTY-LICENSES.yaml', 'THIRD-PARTY-LICENSES-SUPPLEMENT.json']) {
  assets.set(name, readFileSync(join(core, name)));
}
assert.equal(sha(assets.get('fhcore.wasm')), ENGINE_PIN.wasmSha256);
if (check) assert.ok(existsSync(output), 'asset mismatch: missing directory ' + output);
else mkdirSync(output, { recursive: true });
for (const [name, bytes] of assets) {
  const dest = join(output, name);
  if (check) {
    assert.ok(existsSync(dest), 'asset mismatch: missing ' + name);
    assert.equal(sha(readFileSync(dest)), sha(bytes), 'asset mismatch: ' + name);
  } else writeFileSync(dest, bytes);
  console.log(name, bytes.length, sha(bytes));
}
assert.deepEqual(readdirSync(output).sort(), [...assets.keys()].sort());
