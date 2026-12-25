// Loaded only by the table builder for locally exportable drafts with an engine pin.
// The import map resolves the reviewed browser entry and core on this origin.
import { configureEngine, ENGINE_PIN, validateMetadata } from 'fair-bioheaders/browser';

const bundle = 'fhb-e4069b5663d5922e';
const wasmURL = new URL('../metadata/8c435ad3/fhcore.wasm', import.meta.url);
let loading;

async function sha256(bytes) {
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(digest), byte => byte.toString(16).padStart(2, '0')).join('');
}

async function start() {
  const response = await fetch(wasmURL, { mode: 'same-origin', redirect: 'error', credentials: 'omit' });
  if (!response.ok) throw new Error('Missing metadata engine');
  const wasm = new Uint8Array(await response.arrayBuffer());
  if (await sha256(wasm) !== ENGINE_PIN.wasmSha256) throw new Error('Unexpected metadata engine');
  const identity = await configureEngine({ wasm, coreVersion: '0.9.0' });
  if (identity.bundleId !== bundle) throw new Error('Unexpected schema bundle');
}

function fieldPath(record, pointer) {
  if (!pointer?.startsWith('/')) return [];
  return pointer.slice(1).split('/').map(part => {
    const key = part.replace(/~1/g, '/').replace(/~0/g, '~');
    const index = Array.isArray(record) && /^(0|[1-9][0-9]*)$/.test(key);
    record = record && Object.hasOwn(record, key) ? record[key] : undefined;
    return index ? Number(key) : key;
  });
}

// A diagnostic is optional. Only a positive verdict for this exact contract
// can permit a download, even when the engine returned no error details.
export function readingIssues(reading, record, entry) {
  const selection = reading?.selection;
  const identity = reading?.engine;
  if (reading?.backend !== 'engine' || identity?.bundleId !== bundle ||
      identity.wasmSha256 !== ENGINE_PIN.wasmSha256 || identity.version !== ENGINE_PIN.version ||
      identity.engineVersion !== ENGINE_PIN.engine || identity.abiVersion !== ENGINE_PIN.abi ||
      identity.wasmInterface !== ENGINE_PIN.wasmInterface || identity.specCommit !== ENGINE_PIN.specCommit ||
      !entry?.engine || !entry.aliases.includes(record.schema) || record.schemaVersion !== entry.declares ||
      selection?.type !== entry.type || selection.release !== entry.release || selection.draft !== false ||
      selection.schemaFile !== entry.engine.file || selection.schemaSha256 !== entry.engine.sha256) {
    return [{ path: ['schema'], message: 'The metadata engine could not confirm the selected contract.' }];
  }
  const issues = (reading.diagnostics || [])
    .filter(d => d.severity === 'error' || d.code === 'PRECISION.integer')
    .map(d => ({ path: fieldPath(record, d.jsonPointer), message: d.message }));
  if (issues.length) return issues;
  if (reading.valid !== true || reading.outcome !== 'valid' || reading.errors?.length ||
      !reading.layers?.some(layer => layer.layer === 'schema' && layer.status === 'pass')) {
    return [{ path: [], message: 'The local engine did not validate this metadata.' }];
  }
  return [];
}

export async function checkDraft(record, yaml, entry, schemaBytes) {
  // The engine is shared. Verify the small, in-memory snapshot on every
  // generation, even when a different profile already started the engine.
  if (!entry?.engine || !schemaBytes || await sha256(schemaBytes) !== entry.engine.sha256) {
    throw new Error('Unknown form snapshot');
  }
  // Coalesce simultaneous requests, but allow a retry after a failed fetch.
  loading ??= start().catch(error => { loading = undefined; throw error; });
  await loading;
  const issues = readingIssues(await validateMetadata(record), record, entry);
  if (issues.length) return issues;
  return readingIssues(await validateMetadata(yaml, { format: 'yaml' }), record, entry);
}
