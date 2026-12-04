"""Regressions for identical officer comments belonging to different minute items."""
import contextlib
import copy
import importlib.util
import io
import json
import pathlib
import shutil
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('catalogue_build', ROOT / 'catalogue/build_catalogue.py')
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class SummaryContextTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Build the fixture from tracked source rows; no local generated cache is required.
        with tempfile.TemporaryDirectory() as directory:
            temporary = pathlib.Path(directory)
            shutil.copytree(ROOT / 'catalogue/structured', temporary / 'structured')
            shutil.copyfile(ROOT / 'catalogue/historical-links.json', temporary / 'historical-links.json')
            shutil.copyfile(ROOT / 'catalogue/identifier-verifications.json', temporary / 'identifier-verifications.json')
            original_root = build.ROOT
            build.ROOT = temporary
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    cls.model = build.model()
            finally:
                build.ROOT = original_root

    def compile(self, edit=None, model=None):
        with tempfile.TemporaryDirectory() as directory:
            temporary = pathlib.Path(directory)
            shutil.copytree(ROOT / 'catalogue/structured', temporary / 'structured')
            shutil.copyfile(ROOT / 'catalogue/release-inventory.json', temporary / 'release-inventory.json')
            for name in ['index.html', 'app.js']:
                shutil.copyfile(ROOT / 'dist' / name, temporary / name)
            for pattern in ['editorial-output-*.json', 'note-*.json', 'historical-minutes-verification.json', 'identifier-verifications.json']:
                for source in (ROOT / 'catalogue').glob(pattern):
                    shutil.copyfile(source, temporary / source.name)
            if edit:
                edit(temporary)
            original_root, original_site = build.ROOT, build.SITE
            build.ROOT, build.SITE = temporary, temporary
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    return build.compile_site(self.model if model is None else model)
            finally:
                build.ROOT, build.SITE = original_root, original_site

    def test_corrected_smart_glasses_identifier_preserves_one_history(self):
        issues = [i for i in self.model['issues'] if {'1/2026', '215/2026'} & set(i['keys'])]
        self.assertEqual(len(issues), 1)
        issue = issues[0]
        self.assertEqual(issue['id'], 'resolution-1-2026')
        self.assertEqual(set(issue['keys']), {'1/2026', '215/2026'})
        entries = [e for d in issue['days'] for e in d['entries']]
        self.assertEqual(sum(e['type'] == 'decision' for e in entries), 1)
        self.assertEqual(sum(e['type'] == 'note' and e['date'] == '2026-10-14' for e in entries), 1)
        november = next(e for e in entries if e['type'] == 'note' and e['date'] == '2026-11-12')
        self.assertEqual(november['key'], '215/2026')
        status = next(e for e in entries if e['type'] == 'status' and e['date'] == '2026-11-19')
        self.assertEqual(status['key'], '215/2026')
        self.assertIn('to Completed', status['text'])

    def test_corrected_identifier_uses_latest_status_and_retains_both_rows(self):
        issues, _, rows, _ = self.compile()
        issue = next(i for i in issues if i['id'] == 'resolution-1-2026')
        self.assertEqual(issue['status'], 'Completed')
        self.assertIn('22102026:1/2026', rows)
        self.assertIn('19112026:215/2026', rows)
        self.assertIn('215/2026', issue['aliases'])

    def test_december_identifiers_cannot_contaminate_february_decisions(self):
        issues, _, rows, _ = self.compile()
        ev = next(i for i in issues if i['id'] == 'ev-charging-policy')
        sydney = next(i for i in issues if i['id'] == 'resolution-26-2026')
        self.assertNotIn('261/2026', sydney['resolutions'])
        self.assertNotIn('256/2026', ev['resolutions'])
        self.assertNotIn('10122026:25/2026', rows)
        self.assertNotIn('10122026:26/2026', rows)
        expected = {'261/2026': '26/2026', '262/2026': '26/2026',
                    '265/2026': '26/2026', '266/2026': '26/2026',
                    '256/2026': '25/2026', '257/2026': '25/2026',
                    '271/2026': '2/2026'}
        for verified, printed in expected.items():
            row = rows['10122026:' + verified]
            self.assertEqual(row['printedMinuteItem'], printed)
            self.assertEqual(row['meeting'], '2026-11-19')
            issue = next(i for i in issues if verified in i['resolutions'].split(' → '))
            self.assertIn('adopted 19 November 2026 minutes confirm', issue['caution'])

    def test_reviewed_identifier_rejects_changed_context(self):
        source = json.loads((ROOT / 'catalogue/structured/10122026-rows.json').read_text())
        row = next(r for r in source['records'] if r['key'] == '261/2026')
        row['comments'] = 'An unrelated project update.'
        with self.assertRaisesRegex(ValueError, 'Reviewed identifier context differs'):
            build.validate_identifiers(source)

    def test_reviewed_identifier_rejects_reintroduced_duplicate_numbers(self):
        source = json.loads((ROOT / 'catalogue/structured/10122026-rows.json').read_text())
        for row in source['records']:
            if row.get('printedMinuteItem'):
                row['key'] = row['printedMinuteItem']
        with self.assertRaisesRegex(ValueError, 'Duplicate source identities require review'):
            build.validate_identifiers(source)

    def test_changed_physical_source_requires_inventory_review(self):
        def change_source(directory):
            path=directory/'structured/22102026-rows.json'
            doc=json.loads(path.read_text())
            doc['records'][0]['comments']+=' Changed'
            path.write_text(json.dumps(doc))
        with self.assertRaisesRegex(ValueError, 'Release inventory differs'):
            self.compile(change_source)

    def test_unreviewed_inventory_membership_stops_build(self):
        def change_inventory(directory):
            path=directory/'release-inventory.json'
            release=json.loads(path.read_text())
            release['minuteItems'].pop()
            path.write_text(json.dumps(release))
        with self.assertRaisesRegex(ValueError, 'Release inventory differs'):
            self.compile(change_inventory)

    def test_greenwich_gateway_update_does_not_name_austin_crescent(self):
        issues, evidence, _, _ = self.compile()
        issue = next(i for i in issues if i['id'] == 'greenwich-road-177-183')
        update = next(e for e in issue['events'] if e['date'] == '2026-07-14')
        self.assertNotIn('Austin', update['title'])
        self.assertIn('Gateway', update['title'])
        self.assertEqual(update['entries'][0]['resolution'], '110/2026')
        self.assertIn('Gateway determination', evidence[update['entries'][0]['evidence']]['text'])

    def test_performance_review_does_not_inherit_transport_summary(self):
        issues, _, _, _ = self.compile()
        entries = [e for i in issues for d in i['events'] for e in d['entries']
                   if e['resolution'] == '197/2026' and e['kind'] == 'update']
        self.assertTrue(entries)
        for entry in entries:
            self.assertNotIn('transport', (entry['title'] + ' ' + entry['text']).lower())

    def test_cctv_exhibition_does_not_inherit_childcare_title(self):
        issues, _, _, _ = self.compile()
        entries = [e for i in issues for d in i['events'] for e in d['entries']
                   if e['resolution'] == '186/2026' and e['kind'] == 'update']
        self.assertTrue(entries)
        for entry in entries:
            self.assertNotIn('Kindy Cove', entry['title'])

    def test_unreviewed_comments_stop_the_build(self):
        def remove_summaries(directory):
            (directory / 'note-summaries.json').write_text('[]')
        with self.assertRaises(ValueError):
            self.compile(remove_summaries)

    def test_identical_comment_on_a_new_date_requires_its_own_review(self):
        model = copy.deepcopy(self.model)
        issue = next(i for i in model['issues'] if i['id'] == 'greenwich-road-177-183')
        original = next(e for d in issue['days'] for e in d['entries']
                        if e['key'] == '110/2026' and e['type'] == 'note' and e['date'] == '2026-07-14')
        later = dict(original, date='2026-11-14')
        issue['days'].append({'date': '2026-11-14', 'entries': [later]})
        with self.assertRaises(ValueError):
            self.compile(model=model)

    def test_duplicate_summary_bindings_are_rejected(self):
        def duplicate_summary(directory):
            path = directory / 'note-summaries.json'
            records = json.loads(path.read_text())
            records.append(dict(records[0], title='A conflicting title'))
            path.write_text(json.dumps(records))
        with self.assertRaises(ValueError):
            self.compile(duplicate_summary)

    def test_summary_bound_to_different_source_text_is_rejected(self):
        def add_bad_binding(directory):
            path = directory / 'note-summaries.json'
            records = json.loads(path.read_text()) if path.exists() else []
            records.append({'minuteItem': '110/2026', 'date': '2026-07-14',
                            'sourceText': 'An unrelated comment.', 'title': 'Wrong context', 'text': 'Wrong context'})
            path.write_text(json.dumps(records))
        with self.assertRaises(ValueError):
            self.compile(add_bad_binding)


if __name__ == '__main__':
    unittest.main()
