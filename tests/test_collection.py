import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('collection_verify', ROOT / 'tools/verify.py')
verify = importlib.util.module_from_spec(spec)
spec.loader.exec_module(verify)

class CollectionTests(unittest.TestCase):
    def test_full_integrity_and_base_coverage(self):
        self.assertEqual(verify.verify(), 2448)

    def test_root_provider_folders(self):
        names = verify.providers()
        self.assertEqual(len(names), 23)
        for name in ['Anthropic', 'Cursor', 'Google', 'OpenAI', 'Cline', 'RooCode', 'OpenCode', 'Continue', 'Goose']:
            self.assertIn(name, names)
            self.assertTrue((ROOT / name).is_dir())

    def test_no_catalog_or_original_template_substitution(self):
        for name in ['catalog', 'corpus', 'templates', 'index.html', 'package.json']:
            self.assertFalse((ROOT / name).exists())

    def test_all_initial_regular_files_preserved(self):
        entries = json.loads((ROOT / 'metadata/base-inventory.json').read_text())
        regular = [x for x in entries if x['representation'] != 'materialized-internal-alias']
        self.assertEqual(len(regular), 2286)
        self.assertEqual(len(entries), 2325)

    def test_internal_aliases_are_regular_files(self):
        aliases = json.loads((ROOT / 'metadata/materialized-aliases.json').read_text())
        self.assertEqual(len(aliases), 39)
        for record in aliases:
            path = ROOT / record['path']
            self.assertTrue(path.is_file())
            self.assertFalse(path.is_symlink())

    def test_seven_researched_sources(self):
        projects = json.loads((ROOT / 'metadata/research.json').read_text())
        self.assertEqual(len(projects), 7)
        self.assertEqual(sum(x['added_files'] for x in projects), 106)
        self.assertEqual({x['project'] for x in projects}, {'Cline', 'RooCode', 'OpenCode', 'Continue', 'GeminiCLI', 'Codex', 'Goose'})

    def test_new_sources_pinned_and_classified(self):
        records = json.loads((ROOT / 'metadata/sources.json').read_text())
        new = {p: v for p, v in records.items() if '/2026-12-05/' in p}
        self.assertEqual(len(new), 106)
        for path, info in new.items():
            self.assertEqual(len(info['source_commit']), 40)
            self.assertIn('/blob/' + info['source_commit'] + '/', info['url'])
            self.assertNotEqual(info['authenticity'], 'verified-runtime')
            self.assertTrue((ROOT / path).is_file())

    def test_complete_texts_separated_from_fragments(self):
        records = json.loads((ROOT / 'metadata/sources.json').read_text())
        new = [x for p, x in records.items() if '/2026-12-05/' in p]
        self.assertEqual(sum(x['representation'] == 'verbatim-prompt-text' for x in new), 37)
        self.assertEqual(sum(x['representation'] == 'static-prompt-fragment' for x in new), 41)
        self.assertEqual(sum(x['representation'] == 'static-constant-assembly' for x in new), 3)

    def test_license_notices(self):
        self.assertIn('MIT License', (ROOT / 'licenses/OpenCode/LICENSE').read_text())
        for project in ['Cline', 'RooCode', 'Continue', 'GeminiCLI', 'Codex', 'Goose']:
            self.assertIn('Apache License', (ROOT / 'licenses' / project / 'LICENSE').read_text())
        self.assertTrue((ROOT / 'licenses/Codex/NOTICE').is_file())

    def test_rebuild_deterministic(self):
        paths = [ROOT / 'metadata/inventory.json', ROOT / 'metadata/stats.json']
        before = [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]
        verify.build()
        self.assertEqual(before, [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths])

    def test_read_only_check_does_not_change_inventory(self):
        before = (ROOT / 'metadata/inventory.json').read_bytes()
        result = subprocess.run([sys.executable, str(ROOT / 'tools/verify.py')], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn('2448 files verified', result.stdout)
        self.assertEqual(before, (ROOT / 'metadata/inventory.json').read_bytes())

    def test_no_symlinks_or_empty_research(self):
        for name in verify.providers():
            self.assertTrue(any((ROOT / name).rglob('*')))
            self.assertFalse(any(p.is_symlink() for p in (ROOT / name).rglob('*')))

if __name__ == '__main__':
    unittest.main()
