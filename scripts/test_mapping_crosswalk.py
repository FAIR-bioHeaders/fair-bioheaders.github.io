"""Drift coverage for the generated /mappings/ crosswalk (issue #29).

CI runs this through `python3 -m unittest discover -s scripts -p 'test_*.py'`, so the
page cannot outlive the bytes it was rendered from:

1. the pinned upstream artifacts must still equal their recorded digests;
2. the committed fragment must equal what those bytes produce right now;
3. the reader must refuse a changed file shape instead of guessing;
4. the semantic guards must fire — a disposition that appears, a target row that is
   invented, or wording that claims an unrecorded official label, deposit readiness or browser conversion;
5. the fragment must carry the inventory's own vocabulary.
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

import mapping_crosswalk as tools

ROOT = Path(__file__).resolve().parent.parent
PINS = ROOT / 'scripts' / 'mapping-snapshots'


def inventory():
    return tools.read_yaml((PINS / tools.INVENTORY).read_text(encoding='utf-8'), tools.INVENTORY)


def matrix():
    return tools.read_yaml((PINS / tools.MATRIX).read_text(encoding='utf-8'), tools.MATRIX)


def provenance():
    return json.loads((PINS / 'provenance.json').read_text(encoding='utf-8'))


def npp_text():
    return (PINS / tools.NPP_PROFILE).read_text(encoding='utf-8')


class PinnedBytes(unittest.TestCase):
    def test_every_pin_matches_its_recorded_digest(self):
        provenance = tools.load_provenance()
        errors = []
        for name in provenance['files']:
            self.assertTrue(tools.pinned(name, provenance, errors) != '', name)
        self.assertEqual(errors, [])

    def test_a_tampered_pin_is_reported(self):
        provenance = tools.load_provenance()
        provenance['files'][tools.INVENTORY]['sha256'] = '0' * 64
        errors = []
        self.assertEqual(tools.pinned(tools.INVENTORY, provenance, errors), '')
        self.assertTrue(any('no longer match' in error for error in errors), errors)


class YamlSubset(unittest.TestCase):
    """The reader is deliberately narrow; these are the shapes it must survive."""

    def test_compact_nested_sequence_is_rejected_instead_of_misread_as_text(self):
        with self.assertRaisesRegex(ValueError, 'compact nested'):
            tools.read_yaml('a:\n- - x\nb: 1\n', 'unsupported.yml')
        self.assertEqual(tools.read_yaml("a:\n- '- x'\n", 'quoted.yml'), {'a': ['- x']})

    def test_root_counts_and_dispositions(self):
        data = inventory()
        self.assertEqual(len(data['entries']), 24)
        self.assertEqual(len(data['context_entries']), 4)
        self.assertEqual(tools.totals(data), {'conditional': 9, 'unsupported': 15, 'context': 4, 'root': 24})

    def test_empty_flow_sequence_reads_as_empty_list(self):
        entry = next(item for item in inventory()['entries'] if item['kind'] == 'unsupported')
        self.assertEqual(entry['terms'], [])

    def test_folded_scalar_is_joined(self):
        self.assertIn('nested details', inventory()['coverage'])

    def test_hyphenated_keys_and_nested_sequences(self):
        targets = matrix()['targets']
        self.assertIn('dcmi-qualified', targets)
        self.assertTrue(targets['dcmi-qualified']['reference'].startswith('https://'))
        # nested URL sequences: the pinned inventory's qualified-term lists
        # (the old matrix blocking_issues list became prose when FHT was
        # deferred upstream; the reader coverage moves with the shape)
        terms = inventory()['entries'][0]['terms']
        self.assertTrue(terms[0].startswith('http'))

    def test_quoted_scalar_keeps_its_literal_value(self):
        self.assertEqual(inventory()['source_schema_version'], '2.0')

    def test_unsupported_shape_raises_instead_of_guessing(self):
        with self.assertRaises(ValueError):
            tools.read_yaml('anchors: &a one\n  - broken: [unclosed\n', 'shape.yml')


class SemanticGuards(unittest.TestCase):
    def test_clean_pins_validate(self):
        errors = []
        tools.validate(inventory(), matrix(), errors, provenance(), npp_text())
        self.assertEqual(errors, [])

    def test_a_new_disposition_is_rejected(self):
        data = inventory()
        data['entries'][0]['kind'] = 'exact'
        errors = []
        tools.validate(data, matrix(), errors, provenance(), npp_text())
        self.assertTrue(any('unknown here' in error or 'unknown' in error for error in errors), errors)

    def test_an_invented_target_row_is_rejected(self):
        data = matrix()
        data['targets']['datacite']['status'] = 'shipped'
        errors = []
        tools.validate(inventory(), data, errors, provenance(), npp_text())
        self.assertTrue(any('datacite' in error for error in errors), errors)

    def test_conditional_without_a_term_is_rejected(self):
        data = inventory()
        conditional = next(item for item in data['entries'] if item['kind'] == 'conditional')
        conditional['terms'] = []
        errors = []
        tools.validate(data, matrix(), errors, provenance(), npp_text())
        self.assertTrue(any('conditional but names no target term' in error for error in errors), errors)

    def test_a_repinned_source_schema_rejects_the_page_instead_of_rerendering(self):
        data = inventory()
        data['source_schema'] = 'https://w3id.org/fair-bioheaders/fhp/v0.6.0'
        errors = []
        tools.validate(data, matrix(), errors)
        self.assertTrue(any('re-scoped' in error for error in errors), errors)


class GeneratedFragment(unittest.TestCase):
    def test_committed_fragment_equals_the_pinned_bytes(self):
        fragment, errors = tools.build()
        self.assertEqual(errors, [])
        committed = (ROOT / '_includes' / 'mappings' / 'v1-crosswalk.html').read_text(encoding='utf-8')
        self.assertEqual(committed, fragment)

    def test_fragment_carries_the_pinned_identity_and_vocabulary(self):
        fragment, _ = tools.build()
        digest = tools.sha256_bytes((PINS / tools.INVENTORY).read_bytes())
        self.assertIn(f'data-mapping-sha256="{digest}"', fragment)
        self.assertIn('Not projected by mapping v1', fragment)
        self.assertIn('0.1.0-draft.1', fragment)
        self.assertIn('withheld', fragment)

    def test_provenance_urls_are_escaped_inside_href(self):
        provenance = tools.load_provenance()
        evil = 'https://x.org/"onmouseover="alert(1)'
        provenance['files'][tools.INVENTORY]['url'] = evil
        provenance['references']['dcmi'] = evil
        provenance['adoption']['decisionPacket'] = evil
        fragment = tools.render(inventory(), matrix(), provenance, [])
        self.assertNotIn('onmouseover="', fragment)
        self.assertEqual(fragment.count('href="https://x.org/&quot;onmouseover=&quot;alert(1)"'), 3)

    def test_fragment_never_claims_an_unrecorded_label_or_browser_converter(self):
        fragment, _ = tools.build()
        lowered = fragment.lower()
        for phrase in tools.FORBIDDEN:
            self.assertNotIn(phrase, lowered, phrase)

    def test_published_runtime_is_scoped_separately_from_preserved_curated_fixture(self):
        provenance = json.loads((PINS / 'provenance.json').read_text())
        runtime = provenance['runtimeExporter']
        self.assertEqual(runtime['toolkitVersion'], '0.13.1')
        self.assertEqual(runtime['status'], 'shipped')
        self.assertEqual(runtime['profileVersion'], inventory()['profile_version'])
        fragment, errors = tools.build()
        self.assertEqual(errors, [])
        self.assertIn('export-dcmi CLI', fragment)
        self.assertIn('manually curated fixture', fragment)
        self.assertNotIn('ships anywhere else yet', fragment)

    def test_every_root_field_and_context_key_appears(self):
        fragment, _ = tools.build()
        for entry in inventory()['entries']:
            self.assertIn(f'<code>{entry["path"][1:]}</code>', fragment, entry['path'])
        for entry in inventory()['context_entries']:
            self.assertIn(f'<code>{entry["path"][1:]}</code>', fragment, entry['path'])

    def test_check_command_passes_on_the_committed_tree(self):
        result = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'mapping_crosswalk.py'), '--check'],
                                capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class ProvenanceRecord(unittest.TestCase):
    def test_every_pin_names_a_commit_a_url_and_a_digest(self):
        provenance = json.loads((PINS / 'provenance.json').read_text(encoding='utf-8'))
        for name, meta in provenance['files'].items():
            with self.subTest(name=name):
                self.assertRegex(meta['commit'], r'^[0-9a-f]{40}$')
                self.assertTrue(meta['fetchUrl'].startswith('https://raw.githubusercontent.com/'))
                self.assertIn(meta['commit'], meta['fetchUrl'])
                self.assertRegex(meta['sha256'], r'^[0-9a-f]{64}$')
                self.assertRegex(meta['retrieved'], r'^\d{4}-\d{2}-\d{2}$')

    def test_the_adoption_record_states_the_withheld_label(self):
        provenance = json.loads((PINS / 'provenance.json').read_text(encoding='utf-8'))
        self.assertIn('withheld', provenance['adoption']['label'])
        self.assertEqual(provenance['adoption']['profileVersion'], inventory()['profile_version'])
        self.assertEqual(provenance['adoption']['upstreamStatus'], inventory()['status'])




class TargetSetAndNppGuards(unittest.TestCase):
    """Issue #84: provenance-declared expected targets and NPP acceptance
    provenance — the six-target hardcode is gone, the strictness is not."""

    def test_npp_row_present_and_honest_in_the_fragment(self):
        fragment, errors = tools.build()
        self.assertEqual(errors, [])
        self.assertIn('npp-jats-html-doi', fragment)
        self.assertIn('0.1.1', fragment)
        self.assertIn('awaiting its own dated artifact-specific acceptance', fragment)
        self.assertIn('HISTORICAL, that version only', fragment)
        self.assertIn('Q3b) remains <strong>open</strong>', fragment)
        # the null decision is rendered as null, never as href="null"
        self.assertNotIn('<a href="null"', fragment)

    def test_target_added_beyond_the_declaration_is_rejected(self):
        data = matrix()
        data['targets']['schema-org'] = dict(data['targets']['bibtex'])
        errors = []
        tools.validate(inventory(), data, errors, provenance(), npp_text())
        self.assertTrue(any('schema-org' in e and 'unexpected' in e for e in errors), errors)

    def test_target_removed_from_the_matrix_is_rejected(self):
        data = matrix()
        del data['targets'][tools.NPP_TARGET]
        errors = []
        tools.validate(inventory(), data, errors, provenance(), npp_text())
        self.assertTrue(any('drifts from the provenance-declared' in e for e in errors), errors)

    def test_provenance_declaration_missing_is_rejected(self):
        prov = provenance()
        del prov['expectedMatrixTargets']
        errors = []
        tools.validate(inventory(), matrix(), errors, prov, npp_text())
        self.assertTrue(any('expectedMatrixTargets is missing' in e for e in errors), errors)

    def test_adoption_pending_row_must_carry_its_provenance(self):
        for key in ('adoption_decision', 'version_direction', 'historical_acceptance'):
            data = matrix()
            del data['targets'][tools.NPP_TARGET][key]
            errors = []
            tools.validate(inventory(), data, errors, provenance(), npp_text())
            self.assertTrue(any(NPP_MSG in e for e in errors), (key, errors))
    test_adoption_pending_row_must_carry_its_provenance.__test__ = True

    def test_npp_declared_metadata_must_match_the_pinned_bytes(self):
        for tamper in ({'declared_profile_version': '0.1.0-draft.3'},
                       {'declared_status': 'adopted'},
                       {'declared_official': True},
                       {'declared_adoption_decision': 'https://example.invalid/claim'}):
            prov = provenance()
            prov['files'][tools.NPP_PROFILE].update(tamper)
            errors = []
            tools.validate(inventory(), matrix(), errors, prov, npp_text())
            self.assertTrue(any('pinned bytes' in e for e in errors), (tamper, errors))

    def test_deleting_a_declaration_cannot_delete_the_tripwire(self):
        for key in ('declared_profile_version', 'declared_status', 'declared_official',
                    'declared_adoption_decision'):
            prov = provenance()
            del prov['files'][tools.NPP_PROFILE][key]
            errors = []
            tools.validate(inventory(), matrix(), errors, prov, npp_text())
            self.assertTrue(any(f'lacks {key}' in e for e in errors), (key, errors))

    def test_fabricated_matrix_acceptance_must_not_render_as_recorded(self):
        # negative mismatches: every acceptance field rendered from the matrix
        # must equal the pinned authoritative profile
        for key, forged in (('adoption_decision', 'https://example.invalid/fabricated-acceptance'),
                            ('version_direction', 'https://example.invalid/wrong-direction'),
                            ('historical_acceptance', 'https://example.invalid/wrong-history')):
            data = matrix()
            data['targets'][tools.NPP_TARGET][key] = forged
            errors = []
            tools.validate(inventory(), data, errors, provenance(), npp_text())
            self.assertTrue(any(f'{key} renders' in e and forged in e for e in errors), (key, errors))

    def test_null_decision_may_not_be_forged_into_a_recorded_link_either(self):
        # the reverse direction: profile says null, matrix would claim null is a
        # URL decision only if mismatched — a genuine null on both sides passes
        # (the clean pins ARE this control; here the matrix omits the key while
        # the profile keeps null, which is a missing-field failure, not a null)
        data = matrix()
        del data['targets'][tools.NPP_TARGET]['adoption_decision']
        errors = []
        tools.validate(inventory(), data, errors, provenance(), npp_text())
        self.assertTrue(any('lacks adoption_decision' in e for e in errors), errors)

    def test_profile_must_carry_every_rendered_acceptance_field(self):
        # a missing profile field is never an implied null: strip the
        # version_direction line from the pinned profile header and demand the
        # refusal
        text = '\n'.join(line for line in npp_text().splitlines()
                      if not line.startswith('version_direction:'))
        errors = []
        tools.validate(inventory(), matrix(), errors, provenance(), text)
        self.assertTrue(any('profile bytes lack version_direction' in e for e in errors), errors)

    def test_clean_pins_are_the_null_normalization_control(self):
        # matrix spells the decision as plain 'null', profile as a real null:
        # normalized equality must hold and produce no acceptance error
        errors = []
        tools.validate(inventory(), matrix(), errors, provenance(), npp_text())
        self.assertFalse([e for e in errors if 'adoption_decision' in e
                          or 'version_direction' in e or 'historical_acceptance' in e], errors)

    def test_matrix_row_and_profile_version_may_not_disagree(self):
        data = matrix()
        data['targets'][tools.NPP_TARGET]['candidate_version'] = '0.1.0-draft.3'
        errors = []
        tools.validate(inventory(), data, errors, provenance(), npp_text())
        self.assertTrue(any('disagrees with the' in e for e in errors), errors)

    def test_wrapped_quoted_scalars_lose_their_yaml_quotes(self):
        row = matrix()['targets'][tools.NPP_TARGET]
        self.assertFalse(row['remaining'].startswith("'"), row['remaining'][:30])
        self.assertFalse(row['remaining'].endswith("'"))
        # single-line quoted scalars still read correctly (regression)
        self.assertEqual(matrix()['header_types']['FHR']['released_schema_version'], '2.0')

NPP_MSG = 'lacks'


if __name__ == '__main__':
    unittest.main()
