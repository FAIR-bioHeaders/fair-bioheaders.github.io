"""Regression coverage for the documented MathJax opt-in and runtime checks."""
import unittest

from check_site import (
    Page,
    feed_errors,
    fhgm_native_errors,
    mapping_page_errors,
    schema_reference_errors,
    sitemap_path_allowed,
    jsonld_container_errors,
    mathjax_errors,
    parse_srcset,
    publication_itemlist_errors,
    reference_errors,
    MATHJAX_INTEGRITY,
)

PINNED_SCRIPT = f'<script integrity="{MATHJAX_INTEGRITY}" crossorigin="anonymous" id="MathJax-script" src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-mml-chtml.js"></script>'
OPT_IN = '<meta name="fhr:math" content="true">'


class MathJaxChecks(unittest.TestCase):
    def test_ordinary_page_does_not_need_mathjax(self):
        self.assertEqual(mathjax_errors(Page('<p>No mathematical notation.</p>')), [])

    def test_documented_opt_in_is_allowed(self):
        self.assertEqual(mathjax_errors(Page(OPT_IN + PINNED_SCRIPT)), [])

    def test_mathjax_without_opt_in_is_rejected(self):
        self.assertTrue(mathjax_errors(Page(PINNED_SCRIPT)))

    def test_missing_mathjax_on_opted_in_page_is_rejected(self):
        self.assertTrue(mathjax_errors(Page(OPT_IN)))

    def test_unpinned_script_is_rejected(self):
        script = PINNED_SCRIPT.replace('@3.2.2/', '@latest/')
        self.assertTrue(mathjax_errors(Page(OPT_IN + script)))

    def test_duplicate_script_is_rejected(self):
        self.assertTrue(mathjax_errors(Page(OPT_IN + PINNED_SCRIPT * 2)))

    def test_script_without_standard_id_still_requires_opt_in(self):
        self.assertTrue(mathjax_errors(Page(PINNED_SCRIPT.replace(' id="MathJax-script"', ''))))

    def test_missing_integrity_is_rejected(self):
        script = PINNED_SCRIPT.replace(f' integrity="{MATHJAX_INTEGRITY}"', '')
        self.assertTrue(mathjax_errors(Page(OPT_IN + script)))

    def test_wrong_integrity_is_rejected(self):
        self.assertTrue(mathjax_errors(Page(OPT_IN + PINNED_SCRIPT.replace(MATHJAX_INTEGRITY, 'sha384-wrong'))))

    def test_missing_cors_is_rejected(self):
        self.assertTrue(mathjax_errors(Page(OPT_IN + PINNED_SCRIPT.replace(' crossorigin="anonymous"', ''))))

    def test_prose_mention_is_not_a_runtime_script(self):
        self.assertEqual(mathjax_errors(Page('<p>The MathJax-script is optional.</p>')), [])


REFERENCE = (
    '<div class="reference" id="Wright2024" itemscope itemtype="https://schema.org/ScholarlyArticle">'
    '<meta itemprop="name" content="Title">'
    '<span itemprop="author" itemscope itemtype="https://schema.org/Person">'
    '<meta itemprop="givenName" content="Adam"><meta itemprop="familyName" content="Wright"></span>'
    '<span itemprop="identifier" itemscope itemtype="https://schema.org/PropertyValue">'
    '<meta itemprop="propertyID" content="DOI"><meta itemprop="value" content="10.1/x"></span>'
    '<meta itemprop="datePublished" content="2024">'
    '<button class="cite-button" data-cite-key="Wright2024">Cite</button>'
    '<div class="cite-panel" data-cite-panel="Wright2024" hidden>'
    '<pre data-cite-output="Wright2024"></pre>'
    '<button class="cite-copy" data-cite-copy="Wright2024">Copy BibTeX</button>'
    '</div>'
    '</div>'
)


class ReferenceChecks(unittest.TestCase):
    def test_valid_reference_passes(self):
        page = Page(REFERENCE)
        self.assertEqual(reference_errors('index.html', REFERENCE, page), [])

    def test_reference_attribute_order_classes_and_quoting_do_not_hide_errors(self):
        valid = REFERENCE.replace('class="reference" id="Wright2024"',
                                  "id='Wright2024' class='extra reference'")
        self.assertEqual(reference_errors('index.html', valid, Page(valid)), [])
        bad = valid.replace('<meta itemprop="familyName" content="Wright">', '')
        self.assertTrue(reference_errors('index.html', bad, Page(bad)))

    def test_unclosed_reference_is_not_silently_skipped(self):
        bad = REFERENCE[:-6]
        self.assertTrue(any('unclosed' in e for e in reference_errors('index.html', bad, Page(bad))))

    def test_all_missing_citation_bindings_are_not_an_empty_set_pass(self):
        bad = REFERENCE
        for attribute in ('data-cite-key', 'data-cite-output', 'data-cite-copy', 'data-cite-panel'):
            bad = bad.replace(f' {attribute}="Wright2024"', '')
        self.assertTrue(reference_errors('index.html', bad, Page(bad)))

    def test_missing_itemtype_is_reported(self):
        bad = REFERENCE.replace(' itemscope itemtype="https://schema.org/ScholarlyArticle"', '')
        self.assertTrue(reference_errors('index.html', bad, Page(bad)))

    def test_missing_doi_and_repository_is_reported(self):
        bad = REFERENCE.replace('<meta itemprop="propertyID" content="DOI"><meta itemprop="value" content="10.1/x">', '')
        self.assertTrue(reference_errors('index.html', bad, Page(bad)))

    def test_repository_reference_without_doi_passes(self):
        repo = (
            '<div class="reference" id="repo" itemscope itemtype="https://schema.org/SoftwareSourceCode">'
            '<meta itemprop="name" content="Tool">'
            '<span itemprop="author" itemscope itemtype="https://schema.org/Person">'
            '<meta itemprop="givenName" content="A"><meta itemprop="familyName" content="B"></span>'
            '<meta itemprop="codeRepository" content="https://example.org/repo">'
            '<button class="cite-button" data-cite-key="repo">Cite</button>'
            '<div class="cite-panel" data-cite-panel="repo" hidden>'
            '<pre data-cite-output="repo"></pre>'
            '<button class="cite-copy" data-cite-copy="repo">Copy BibTeX</button>'
            '</div></div>'
        )
        self.assertEqual(reference_errors('index.html', repo, Page(repo)), [])

    def test_mismatched_cite_output_is_reported(self):
        bad = REFERENCE.replace('<pre data-cite-output="Wright2024"></pre>', '')
        self.assertTrue(reference_errors('index.html', bad, Page(bad)))

    def test_missing_copy_button_is_reported(self):
        bad = REFERENCE.replace('<button class="cite-copy" data-cite-copy="Wright2024">Copy BibTeX</button>', '')
        self.assertTrue(reference_errors('index.html', bad, Page(bad)))

    def test_nested_panel_does_not_break_reference_scan(self):
        # The citation panel is a nested div; both references must still parse.
        two = REFERENCE + REFERENCE.replace('Wright2024', 'Cannon2025')
        self.assertEqual(reference_errors('index.html', two, Page(two)), [])

    def test_article_without_date_is_reported(self):
        bad = REFERENCE.replace('<meta itemprop="datePublished" content="2024">', '')
        self.assertTrue(reference_errors('index.html', bad, Page(bad)))

    def test_issue_number_requires_publication_issue(self):
        bad = REFERENCE.replace(
            '<meta itemprop="datePublished" content="2024">',
            '<meta itemprop="issueNumber" content="3">'
            '<span itemprop="isPartOf" itemscope itemtype="https://schema.org/Periodical">'
            '<meta itemprop="name" content="J"></span>'
            '<meta itemprop="datePublished" content="2024">')
        self.assertTrue(any('PublicationIssue' in e for e in reference_errors('index.html', bad, Page(bad))))

    def test_valid_volume_issue_hierarchy_passes(self):
        node = (
            '<div class="reference" id="a" itemscope itemtype="https://schema.org/ScholarlyArticle">'
            '<meta itemprop="name" content="T">'
            '<span itemprop="author" itemscope itemtype="https://schema.org/Person">'
            '<meta itemprop="givenName" content="A"><meta itemprop="familyName" content="B"></span>'
            '<span itemprop="identifier" itemscope itemtype="https://schema.org/PropertyValue">'
            '<meta itemprop="propertyID" content="DOI"><meta itemprop="value" content="10.1/x"></span>'
            '<meta itemprop="datePublished" content="2024">'
            '<span itemprop="isPartOf" itemscope itemtype="https://schema.org/PublicationIssue">'
            '<meta itemprop="issueNumber" content="3">'
            '<span itemprop="isPartOf" itemscope itemtype="https://schema.org/PublicationVolume">'
            '<meta itemprop="volumeNumber" content="25">'
            '<span itemprop="isPartOf" itemscope itemtype="https://schema.org/Periodical">'
            '<meta itemprop="name" content="J"></span></span></span>'
            '<button class="cite-button" data-cite-key="a">Cite</button>'
            '<div class="cite-panel" data-cite-panel="a" hidden>'
            '<pre data-cite-output="a"></pre>'
            '<button class="cite-copy" data-cite-copy="a">Copy BibTeX</button>'
            '</div></div>'
        )
        self.assertEqual(reference_errors('index.html', node, Page(node)), [])

    def test_volume_only_hierarchy_passes(self):
        hierarchy = (
            '<span itemprop="isPartOf" itemscope itemtype="https://schema.org/PublicationVolume">'
            '<meta itemprop="volumeNumber" content="2026">'
            '<span itemprop="isPartOf" itemscope itemtype="https://schema.org/Periodical">'
            '<meta itemprop="name" content="Database"></span></span>'
        )
        node = REFERENCE.replace(
            '<meta itemprop="datePublished" content="2024">',
            '<meta itemprop="datePublished" content="2024">' + hierarchy,
        )
        self.assertEqual(reference_errors('index.html', node, Page(node)), [])

    def test_misplaced_issue_number_does_not_pass_with_empty_issue_scope(self):
        hierarchy = (
            '<span itemprop="isPartOf" itemscope itemtype="https://schema.org/Periodical">'
            '<meta itemprop="issueNumber" content="3"><meta itemprop="name" content="J"></span>'
            '<span itemprop="other" itemscope itemtype="https://schema.org/PublicationIssue"></span>'
        )
        node = REFERENCE.replace(
            '<meta itemprop="datePublished" content="2024">',
            '<meta itemprop="datePublished" content="2024">' + hierarchy,
        )
        errors = reference_errors('index.html', node, Page(node))
        self.assertTrue(any('container hierarchy' in error for error in errors))
        self.assertTrue(any('issueNumber must belong' in error for error in errors))


class ItemListChecks(unittest.TestCase):
    def test_exact_ordered_urls_pass(self):
        urls = ['https://fhref.org/publication/a',
                'https://fhref.org/publication/b']
        item_list = {'itemListElement': [
            {'item': {'url': url}} for url in urls
        ]}
        self.assertEqual(publication_itemlist_errors(item_list, urls), [])

    def test_duplicate_item_url_is_reported(self):
        duplicate = 'https://fhref.org/publication/a'
        item_list = {'itemListElement': [
            {'item': {'url': duplicate}}, {'item': {'url': duplicate}}
        ]}
        errors = publication_itemlist_errors(
            item_list,
            [duplicate, 'https://fhref.org/publication/b'],
        )
        self.assertTrue(any('duplicate' in error for error in errors))
        self.assertTrue(any('order do not match' in error for error in errors))

    def test_wrong_order_is_reported(self):
        urls = ['https://fhref.org/publication/a',
                'https://fhref.org/publication/b']
        item_list = {'itemListElement': [
            {'item': {'url': urls[1]}}, {'item': {'url': urls[0]}}
        ]}
        self.assertTrue(publication_itemlist_errors(item_list, urls))


class JsonLdHierarchyChecks(unittest.TestCase):
    def test_volume_only_hierarchy_passes(self):
        article = {'isPartOf': {
            '@type': 'PublicationVolume',
            'volumeNumber': '2026',
            'isPartOf': {'@type': 'Periodical', 'name': 'Database'},
        }}
        self.assertEqual(jsonld_container_errors(article, 'publication/x'), [])

    def test_volume_only_rejects_an_empty_issue(self):
        article = {'isPartOf': {
            '@type': 'PublicationIssue',
            'isPartOf': {
                '@type': 'PublicationVolume',
                'volumeNumber': '2026',
                'isPartOf': {'@type': 'Periodical', 'name': 'Database'},
            },
        }}
        self.assertTrue(jsonld_container_errors(article, 'publication/x'))


class FeedChecks(unittest.TestCase):
    FEED_URL = 'https://fhref.org/publications/feed.xml'
    ENTRY_URL = 'https://fhref.org/publication/x'
    ENTRY_DATE = '2026-01-01T00:00:00+00:00'

    def write_feed(self, feed):
        import tempfile
        from pathlib import Path
        directory = tempfile.TemporaryDirectory()
        path = Path(directory.name) / 'feed.xml'
        path.write_text(feed)
        self.addCleanup(directory.cleanup)
        return path

    def valid_feed(self, entry=ENTRY_URL, published=ENTRY_DATE, updated=ENTRY_DATE,
                   self_url=FEED_URL, feed_updated=ENTRY_DATE):
        return (
            '<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">'
            f'<link rel="self" href="{self_url}"/>'
            f'<updated>{feed_updated}</updated>'
            f'<entry><id>{entry}</id><published>{published}</published>'
            f'<updated>{updated}</updated>'
            f'<link rel="alternate" href="{self.ENTRY_URL}"/>'
            '<link href="https://doi.org/10.1/x"/></entry></feed>'
        )

    def test_valid_feed_passes(self):
        path = self.write_feed(self.valid_feed())
        expected = {self.ENTRY_URL: self.ENTRY_DATE}
        self.assertEqual(feed_errors(path, self.FEED_URL, expected), [])

    def test_entry_outside_origin_is_reported(self):
        path = self.write_feed(self.valid_feed(entry='https://evil.example/x'))
        self.assertTrue(feed_errors(
            path, self.FEED_URL, {self.ENTRY_URL: self.ENTRY_DATE}
        ))

    def test_missing_publication_entry_is_reported(self):
        feed = self.valid_feed().replace(
            f'<entry><id>{self.ENTRY_URL}</id><published>{self.ENTRY_DATE}</published>'
            f'<updated>{self.ENTRY_DATE}</updated><link rel="alternate" href="{self.ENTRY_URL}"/>'
            '<link href="https://doi.org/10.1/x"/></entry>',
            '',
        )
        path = self.write_feed(feed)
        self.assertTrue(feed_errors(
            path, self.FEED_URL, {self.ENTRY_URL: self.ENTRY_DATE}
        ))

    def test_noncanonical_self_link_is_reported(self):
        path = self.write_feed(self.valid_feed(
            self_url=self.FEED_URL + '-old',
        ))
        self.assertTrue(feed_errors(
            path, self.FEED_URL, {self.ENTRY_URL: self.ENTRY_DATE}
        ))

    def test_missing_or_malformed_feed_timestamp_is_reported(self):
        path = self.write_feed(self.valid_feed(feed_updated='not-a-date'))
        errors = feed_errors(path, self.FEED_URL, {self.ENTRY_URL: self.ENTRY_DATE})
        self.assertTrue(any('feed has missing or invalid updated' in error for error in errors))

    def test_malformed_entry_timestamp_is_reported(self):
        path = self.write_feed(self.valid_feed(updated=''))
        errors = feed_errors(path, self.FEED_URL, {self.ENTRY_URL: self.ENTRY_DATE})
        self.assertTrue(any('invalid updated timestamp' in error for error in errors))

    def test_entry_date_must_match_publication(self):
        path = self.write_feed(self.valid_feed(published='2026-01-02T00:00:00+00:00'))
        errors = feed_errors(path, self.FEED_URL, {self.ENTRY_URL: self.ENTRY_DATE})
        self.assertTrue(any('does not match publication date' in error for error in errors))


class ElementIDChecks(unittest.TestCase):
    def test_duplicate_ids_are_detected(self):
        self.assertEqual(Page('<div id="a"></div><pre id="a"></pre>').duplicate_ids, {'a'})

    def test_distinct_ids_are_allowed(self):
        self.assertEqual(Page('<div id="a"></div><pre id="b"></pre>').duplicate_ids, set())


class SrcsetChecks(unittest.TestCase):
    def test_width_descriptors_are_stripped(self):
        self.assertEqual(parse_srcset('/a.webp 480w, /b.webp 960w'), ['/a.webp', '/b.webp'])

    def test_density_descriptors_are_stripped(self):
        self.assertEqual(parse_srcset('/a.png 1x, /b.png 2x'), ['/a.png', '/b.png'])

    def test_empty_and_descriptorless_candidates(self):
        self.assertEqual(parse_srcset(''), [])
        self.assertEqual(parse_srcset('/only.webp'), ['/only.webp'])

    def test_srcset_urls_are_checked(self):
        # A broken variant that only appears in srcset must be reported.
        page = Page('<img src="/images/ok.jpg" srcset="/images/ok.jpg 480w, /images/missing.jpg 960w" alt="x">')
        self.assertIn('/images/missing.jpg', page.links)


class IconFontChecks(unittest.TestCase):
    def test_plain_italic_is_allowed(self):
        self.assertEqual(Page('<i>emphasis</i>').icons, [])

    def test_font_awesome_markup_is_detected(self):
        for markup in ('<i class="fa fa-clock-o"></i>',
                       '<i class="fas fa-calendar"></i>',
                       '<i class="fab fa-github"></i>',
                       '<i class="far fa-star"></i>'):
            self.assertTrue(Page(markup).icons, markup)

    def test_icons_on_other_elements_are_detected(self):
        for markup in ('<span class="fa fa-calendar"></span>',
                       '<span class="fa-calendar"></span>'):
            self.assertTrue(Page(markup).icons, markup)

    def test_unrelated_class_containing_fa_is_allowed(self):
        self.assertEqual(Page('<i class="factual"></i>').icons, [])


if __name__ == '__main__':
    unittest.main()


class SitemapAllowListChecks(unittest.TestCase):
    def test_existing_and_new_routes_are_allowed(self):
        for path in ('/', '/publications/', '/resources/', '/guide/', '/table-builder/', '/fhgm-builder/',
                     '/metadata-viewer/', '/specifications/', '/specifications/fhr/',
                     '/specifications/fht/', '/specifications/fhp/', '/specifications/fhgff3/',
                     '/specifications/fhgm/', '/mappings/', '/tools/', '/tools/r/',
                     '/tools/javascript/', '/tools/java/', '/tools/julia/', '/language-libraries/', '/how-it-works/', '/janeway-plugin/', '/support/'):
            with self.subTest(path=path):
                self.assertTrue(sitemap_path_allowed(path))

    def test_publication_pages_stay_allowed_by_prefix(self):
        self.assertTrue(sitemap_path_allowed('/publication/some-paper/'))

    def test_unlisted_route_is_rejected(self):
        for path in ('/terms/', '/sitemap/', '/specifications/fhgmx/', '/specifications'):
            with self.subTest(path=path):
                self.assertFalse(sitemap_path_allowed(path))


def reference_fixture(page='fhr', schema_type='FHR', draft=False, alias=True,
                      caption=True, scopes=True, focusable=True):
    caption_html = '<caption>Fields</caption>' if caption else ''
    scope = ' scope="col"' if scopes else ''
    row_scope = ' scope="row"' if scopes else ''
    region = ('<div class="field-table" role="region" tabindex="0" aria-label="FHR top-level fields">'
              if focusable else '<div class="field-table">')
    notice = '<div class="spec-notice spec-notice--draft" role="note">Draft</div>' if draft else ''
    alias_link = (f'<a href="https://w3id.org/fair-bioheaders/{page}/' + ('v0.7.0' if page == 'fht' else 'v0.6.0') + '">schema</a>' if alias else '')
    return (
        f'{notice}{alias_link}'
        '<ul class="schema-links"><li><a href="https://github.com/FAIR-bioHeaders/'
        'FAIR-bioHeaders-Specification/blob/main/schemas/versions.json">registry</a></li></ul>'
        f'{region}<table>{caption_html}<thead><tr><th{scope}>Field</th></tr></thead>'
        f'<tbody><tr><th{row_scope}>genome</th><td>string</td></tr></tbody></table></div>'
        '<p class="reference-provenance" data-schema-type="{}" data-schema-sha256="{}">'
        'generated</p>'.format(schema_type, PINNED_DIGESTS[schema_type.lower()])
    )


def pinned_digest(page):
    """The digest the generated reference is expected to carry."""
    import hashlib
    from pathlib import Path
    from check_site import SCHEMA_PAGES, SCHEMA_SNAPSHOTS
    return hashlib.sha256((SCHEMA_SNAPSHOTS / SCHEMA_PAGES[page][1]).read_bytes()).hexdigest()


PINNED_DIGESTS = {page: pinned_digest(page) for page in ('fhr', 'fht', 'fhp', 'fhgff3')}


class SchemaReferenceChecks(unittest.TestCase):
    def test_generated_reference_renders_cleanly(self):
        self.assertEqual(
            schema_reference_errors('specifications/fhr/index.html', reference_fixture()), [])

    def test_other_pages_are_not_checked(self):
        self.assertEqual(schema_reference_errors('guide/index.html', '<p>Anything</p>'), [])

    def test_missing_digest_is_reported(self):
        broken = reference_fixture().replace(PINNED_DIGESTS['fhr'], '0' * 64)
        self.assertTrue(any('pinned schema bytes' in error
                            for error in schema_reference_errors('specifications/fhr/index.html', broken)))

    def test_uncaptioned_table_is_reported(self):
        errors = schema_reference_errors('specifications/fhp/index.html', reference_fixture(page='fhp', schema_type='FHP', caption=False))
        self.assertTrue(any('<caption>' in error for error in errors))

    def test_unscoped_header_is_reported(self):
        errors = schema_reference_errors('specifications/fhp/index.html', reference_fixture(page='fhp', schema_type='FHP', scopes=False))
        self.assertTrue(any('scope=' in error for error in errors))

    def test_unreachable_scroll_region_is_reported(self):
        errors = schema_reference_errors('specifications/fhgff3/index.html',
                                         reference_fixture(page='fhgff3', schema_type='FHGFF3', focusable=False))
        self.assertTrue(any('keyboard reachable' in error for error in errors))

    def test_released_fht_page_with_stale_draft_notice_is_reported(self):
        errors = schema_reference_errors('specifications/fht/index.html',
                                         reference_fixture(page='fht', schema_type='FHT', draft=True))
        self.assertTrue(any('current draft notice' in error for error in errors))

    def test_fht_page_may_not_claim_a_release_without_fht(self):
        forged = reference_fixture(page='fht', schema_type='FHT', draft=True) + \
            '<a href="https://w3id.org/fair-bioheaders/fht/v0.6.0">released</a>'
        errors = schema_reference_errors('specifications/fht/index.html', forged)
        self.assertTrue(any('unsupported release alias' in error for error in errors))

    def test_released_page_must_link_its_fixed_url(self):
        errors = schema_reference_errors('specifications/fhr/index.html',
                                         reference_fixture(alias=False))
        self.assertTrue(any('fixed release schema URL' in error for error in errors))


def mapping_fixture(digest=None, disposition=True, withheld=True, version=True,
                    authority=True, extra='', caption=True, scope=True, scroll=True):
    """A minimal rendering of the /mappings/ page with one generated crosswalk table."""
    import hashlib
    from pathlib import Path
    from check_site import MAPPING_INVENTORY, MAPPING_SNAPSHOTS
    pinned = digest or hashlib.sha256((MAPPING_SNAPSHOTS / MAPPING_INVENTORY).read_bytes()).hexdigest()
    parts = [f'<p class="reference-provenance" data-mapping-sha256="{pinned}">generated</p>']
    if disposition:
        parts.append('<td>Not projected by mapping v1</td>')
    if withheld:
        parts.append('<p>the label is withheld until a deterministic exporter ships</p>')
    if version:
        parts.append('<code>0.1.0-draft.1</code>')
    if authority:
        parts.append('<a href="https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/'
                     'blob/1e6d692a/mappings/proposals/assembly-dcmi.yml">inventory</a>')
    region_open = ('<div class="field-table" role="region" tabindex="0" aria-label="Crosswalk">'
                   if scroll else '<div class="field-table">')
    parts.append(region_open + '<table>'
                 + ('<caption>Crosswalk</caption>' if caption else '')
                 + '<thead><tr>' + ('<th scope="col">' if scope else '<th>') + 'Field</th></tr></thead>'
                 '<tbody><tr><th scope="row">genome</th><td>value</td></tr></tbody></table></div>')
    return ''.join(parts) + extra


class MappingPageChecks(unittest.TestCase):
    """The /mappings/ page renders the pinned v1 surface and never overstates it."""

    def test_generated_crosswalk_renders_cleanly(self):
        self.assertEqual(mapping_page_errors('mappings/index.html', mapping_fixture()), [])

    def test_other_pages_are_not_checked(self):
        self.assertEqual(mapping_page_errors('guide/index.html', '<p>Anything</p>'), [])
        self.assertEqual(mapping_page_errors('specifications/fhr/index.html', mapping_fixture()), [])

    def test_stale_pinned_digest_is_reported(self):
        errors = mapping_page_errors('mappings/index.html', mapping_fixture(digest='0' * 64))
        self.assertTrue(any('pinned' in error for error in errors), errors)

    def test_lost_disposition_vocabulary_is_reported(self):
        errors = mapping_page_errors('mappings/index.html', mapping_fixture(disposition=False))
        self.assertTrue(any('disposition' in error for error in errors), errors)

    def test_lost_withheld_label_notice_is_reported(self):
        errors = mapping_page_errors('mappings/index.html', mapping_fixture(withheld=False))
        self.assertTrue(any('withheld' in error for error in errors), errors)

    def test_lost_profile_version_is_reported(self):
        errors = mapping_page_errors('mappings/index.html', mapping_fixture(version=False))
        self.assertTrue(any('profile version' in error for error in errors), errors)

    def test_missing_upstream_link_is_reported(self):
        errors = mapping_page_errors('mappings/index.html', mapping_fixture(authority=False))
        self.assertTrue(any('upstream artifact' in error for error in errors), errors)

    def test_shipped_runtime_exporter_does_not_grant_an_official_label(self):
        text = mapping_fixture(extra='<p>Published0.13.1 ships the narrow export-dcmi CLI.</p>')
        self.assertEqual(mapping_page_errors('mappings/index.html', text), [])

    def test_official_label_claim_is_rejected(self):
        for phrase in ('Official guidance from FAIR BioHeaders.',
                       'this is an official mapping',
                       'the field is unmappable',
                       'this page exports a mapped file',
                       'deposit-ready output is produced'):
            with self.subTest(phrase=phrase):
                errors = mapping_page_errors('mappings/index.html', mapping_fixture(extra=f'<p>{phrase}</p>'))
                self.assertTrue(any('do not support' in error for error in errors), errors)

    def test_table_markup_and_scroll_region_are_enforced(self):
        self.assertTrue(mapping_page_errors('mappings/index.html', mapping_fixture(caption=False)))
        self.assertTrue(mapping_page_errors('mappings/index.html', mapping_fixture(scope=False)))
        self.assertTrue(mapping_page_errors('mappings/index.html', mapping_fixture(scroll=False)))


def fhgm_fixture(notice=True, authority=True, alias=False, table=False, native_link=False, draft=False):
    parts = []
    if notice:
        parts.append('<div class="spec-notice" role="note" data-fhgm-release="v0.8.0" '
                     'data-fhgm-contract-version="0.1">Published native model contract.</div>')
    if authority:
        parts.append('<a href="https://github.com/FAIR-bioHeaders/FAIR-bioHeaders-Specification/'
                     'blob/v0.8.0/model-contracts/fhgm/0.1/publication.json">publication.json</a>')
    if alias:
        parts.append('<a href="https://w3id.org/fair-bioheaders/fhgm/v0.8.0">invented header alias</a>')
    if native_link:
        parts.append('<a href="https://w3id.org/fair-bioheaders/model-contracts/fhgm/0.1">pending alias</a>')
    if draft:
        parts.append('<div class="spec-notice--draft">Current draft</div>')
    if table:
        parts.append('<div class="field-table"><table><caption>Fields</caption></table></div>')
    return ''.join(parts)


class FhgmNativePageChecks(unittest.TestCase):
    """Native publication does not make a fifth header or activate an alias."""

    def test_native_overview_renders_cleanly(self):
        self.assertEqual(fhgm_native_errors('specifications/fhgm/index.html', fhgm_fixture()), [])

    def test_other_pages_are_not_checked(self):
        self.assertEqual(fhgm_native_errors('specifications/fht/index.html', '<p>Anything</p>'), [])
        self.assertEqual(fhgm_native_errors('guide/index.html', fhgm_fixture(alias=True, table=True)), [])

    def test_missing_publication_notice_is_reported(self):
        errors = fhgm_native_errors('specifications/fhgm/index.html', fhgm_fixture(notice=False))
        self.assertTrue(any('published model/version notice' in error for error in errors))

    def test_missing_immutable_authority_link_is_reported(self):
        errors = fhgm_native_errors('specifications/fhgm/index.html', fhgm_fixture(authority=False))
        self.assertTrue(any('publication.json authority' in error for error in errors))

    def test_forged_header_alias_is_reported(self):
        errors = fhgm_native_errors('specifications/fhgm/index.html', fhgm_fixture(alias=True))
        self.assertTrue(any('invents an FHGM header alias' in error for error in errors))

    def test_pending_native_alias_link_is_reported(self):
        errors = fhgm_native_errors('specifications/fhgm/index.html', fhgm_fixture(native_link=True))
        self.assertTrue(any('pending native alias as live' in error for error in errors))

    def test_logical_identifier_without_network_claim_is_allowed(self):
        text = fhgm_fixture() + '<code>https://w3id.org/fair-bioheaders/model-contracts/fhgm/0.1</code>'
        self.assertEqual(fhgm_native_errors('specifications/fhgm/index.html', text), [])

    def test_stale_current_draft_notice_is_reported(self):
        errors = fhgm_native_errors('specifications/fhgm/index.html', fhgm_fixture(draft=True))
        self.assertTrue(any('current draft notice' in error for error in errors))

    def test_generated_header_inventory_is_rejected(self):
        errors = fhgm_native_errors('specifications/fhgm/index.html', fhgm_fixture(table=True))
        self.assertTrue(any('unrequested generated header inventory' in error for error in errors))


if __name__ == '__main__':
    unittest.main()


class PublicationIdentityChecks(unittest.TestCase):
    def test_highwire_jsonld_and_visible_doi_must_agree(self):
        from check_site import publication_identity_errors
        article = {'headline': 'Example', 'identifier': {'value': '10.1234/example'},
                   'sameAs': 'https://doi.org/10.1234/example'}
        text = ('<meta name="citation_title" content="Example">'
                '<meta name="citation_doi" content="10.1234/example">'
                '<a href="https://doi.org/10.1234/example">Paper</a>')
        self.assertEqual(publication_identity_errors(article, Page(text), 'paper'), [])
        for old, new in [('content="Example"', 'content="Other"'),
                         ('content="10.1234/example"', 'content="10.1234/other"'),
                         ('href="https://doi.org/10.1234/example"', 'href="https://doi.org/10.1234/other"')]:
            with self.subTest(old=old):
                self.assertTrue(publication_identity_errors(article, Page(text.replace(old, new)), 'paper'))
        article['identifier']['value'] = 'not-a-doi'
        self.assertTrue(publication_identity_errors(article, Page(text), 'paper'))


class SitemapCompletenessChecks(unittest.TestCase):
    def test_both_allowlists_agree_and_offline_requires_every_adopted_route(self):
        from check_site import INDEXABLE_PAGES, ORIGIN, sitemap_route_errors
        from check_deployed import INDEXABLE
        self.assertEqual(set(INDEXABLE_PAGES), set(INDEXABLE))
        complete = [ORIGIN + route for route in INDEXABLE_PAGES]
        self.assertEqual(sitemap_route_errors(complete), [])
        missing = [url for url in complete if not url.endswith('/tools/julia/')]
        self.assertTrue(any('/tools/julia/' in e for e in sitemap_route_errors(missing)))
        self.assertTrue(any('outside' in e for e in sitemap_route_errors(complete + ['https://evil.test/'])))
