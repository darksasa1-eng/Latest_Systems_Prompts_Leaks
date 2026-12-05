import contextlib
import csv
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('archive_catalog', ROOT / 'tools/catalog.py')
archive = importlib.util.module_from_spec(spec)
spec.loader.exec_module(archive)

class CatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = archive.records()
        cls.by_kind = {}
        for row in cls.records:
            cls.by_kind.setdefault(row['kind'], []).append(row)

    def test_inventory_and_hashes(self):
        self.assertEqual(archive.verify(), 2351)

    def test_classification_counts(self):
        self.assertEqual(len(self.by_kind['community-archive']), 2286)
        self.assertEqual(len(self.by_kind['original-template']), 48)
        self.assertEqual(len(self.by_kind['open-source-prompt-code']), 17)

    def test_unique_ids_and_paths(self):
        self.assertEqual(len({x['id'] for x in self.records}), len(self.records))
        self.assertEqual(len({x['path'] for x in self.records}), len(self.records))

    def test_unverified_archive_labels(self):
        self.assertTrue(all(x['authenticity'] == 'unverified' for x in self.by_kind['community-archive']))

    def test_original_templates_are_not_leaks(self):
        self.assertTrue(all(x['authenticity'] == 'authored-template-not-a-leak' for x in self.by_kind['original-template']))
        self.assertEqual(len({x['category'] for x in self.by_kind['original-template']}), 8)
        for row in self.by_kind['original-template']:
            text = archive.content(row)
            self.assertIn('Classification: original-template', text)
            for section in ['## Role', '## Working method', '## Response contract', '## Boundaries']:
                self.assertIn(section, text)

    def test_open_source_notices(self):
        self.assertIn('Apache License', (ROOT / 'licenses/Aider-Apache-2.0.txt').read_text())
        for row in self.by_kind['open-source-prompt-code']:
            self.assertEqual(row['license'], 'Apache-2.0')
            self.assertTrue(row['source_url'].startswith('https://github.com/Aider-AI/aider/blob/'))

    def test_record_types_not_all_claimed_as_prompts(self):
        kinds = {x['record_type'] for x in self.records}
        self.assertEqual(kinds, {'document', 'asset', 'supporting-source'})
        self.assertTrue(any(not x['text'] for x in self.records))

    def test_no_missing_preview_targets(self):
        for row in self.records:
            self.assertTrue(archive.safe_path(row['path']).is_file())

    def test_path_escape_rejected(self):
        for path in ['/etc/passwd', '../secret', 'corpus/../../secret', 'tools/catalog.py', '']:
            with self.assertRaises(ValueError):
                archive.safe_path(path)

    def test_binary_show_rejected(self):
        row = next(x for x in self.records if not x['text'])
        with self.assertRaises(ValueError):
            archive.content(row)

    def test_terminal_controls_removed(self):
        value = archive.clean('safe\x1b[31m\x00\u202eevil\nnext\titem')
        self.assertNotIn('\x1b', value)
        self.assertNotIn('\x00', value)
        self.assertNotIn('\u202e', value)
        self.assertIn('\n', value)

    def test_duplicate_groups_match_hashes(self):
        groups = json.loads((ROOT / 'catalog/duplicates.json').read_text())
        by_id = {x['id']: x for x in self.records}
        self.assertGreater(len(groups), 0)
        for group in groups:
            self.assertGreater(len(group['ids']), 1)
            self.assertTrue(all(by_id[i]['sha256'] == group['sha256'] for i in group['ids']))

    def test_csv_matches_catalog(self):
        with (ROOT / 'catalog/index.csv').open(newline='') as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(len(rows), len(self.records))
        self.assertEqual({x['id'] for x in rows}, {x['id'] for x in self.records})

    def test_stats_match_actual(self):
        stats = json.loads((ROOT / 'catalog/stats.json').read_text())
        self.assertEqual(stats['records'], len(self.records))
        self.assertEqual(stats['bytes'], sum(x['bytes'] for x in self.records))

    def test_build_is_deterministic(self):
        paths = ['index.html', 'catalog/index.json', 'catalog/index.csv', 'catalog/stats.json', 'catalog/duplicates.json']
        before = {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in paths}
        archive.build()
        self.assertEqual(before, {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in paths})

    def test_search_original(self):
        capture = io.StringIO()
        with contextlib.redirect_stdout(capture):
            self.assertEqual(archive.main(['search', 'concurrency', '--kind', 'original-template', '--json']), 0)
        rows = json.loads(capture.getvalue())
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['provider'], 'Original')

    def test_content_search(self):
        capture = io.StringIO()
        with contextlib.redirect_stdout(capture):
            archive.main(['search', 'happens-before', '--kind', 'original-template', '--content', '--json'])
        self.assertTrue(json.loads(capture.getvalue()))

    def test_search_limit(self):
        for value in ['0', '1001']:
            with self.assertRaises(ValueError):
                archive.main(['search', '--limit', value])

    def test_unknown_id_rejected(self):
        with self.assertRaises(ValueError):
            archive.select('does-not-exist')

    def test_diff_identical(self):
        capture = io.StringIO()
        identity = self.records[0]['id']
        with contextlib.redirect_stdout(capture):
            archive.main(['diff', identity, identity])
        self.assertEqual(capture.getvalue(), '')

    def test_cli_failure_exit(self):
        result = subprocess.run([sys.executable, str(ROOT / 'tools/catalog.py'), 'show', 'unknown'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 2)
        self.assertNotIn('Traceback', result.stderr)

if __name__ == '__main__':
    unittest.main()
