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
        self.assertEqual(verify.verify(), 2475)

    def test_root_provider_folders(self):
        names = verify.providers()
        self.assertEqual(len(names), 28)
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

    def test_fifteen_researched_projects(self):
        projects = json.loads((ROOT / 'metadata/research.json').read_text())
        self.assertEqual(len(projects), 15)
        self.assertEqual(sum(x['added_files'] for x in projects), 129)
        self.assertEqual({x['project'] for x in projects}, {'Cline', 'RooCode', 'OpenCode', 'Continue', 'GeminiCLI', 'Codex', 'Goose', 'BrowserUse', 'OpenHands', 'DeepAgents', 'DeerFlow', 'OpenDeepResearch', 'AnthropicCookbook', 'AnthropicQuickstarts', 'MetaLlamaCookbook'})

    def test_new_sources_pinned_and_classified(self):
        records = json.loads((ROOT / 'metadata/sources.json').read_text())
        new = {p: v for p, v in records.items() if '/2026-12-05/' in p}
        self.assertEqual(len(new), 129)
        for path, info in new.items():
            self.assertEqual(len(info['source_commit']), 40)
            self.assertIn('/blob/' + info['source_commit'] + '/', info['url'])
            self.assertNotEqual(info['authenticity'], 'verified-runtime')
            self.assertTrue((ROOT / path).is_file())

    def test_complete_texts_separated_from_fragments(self):
        records = json.loads((ROOT / 'metadata/sources.json').read_text())
        new = [x for p, x in records.items() if '/2026-12-05/' in p and x.get('edition') not in {'0.3.0', '0.4.0'}]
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
        self.assertIn('2475 files verified', result.stdout)
        self.assertEqual(before, (ROOT / 'metadata/inventory.json').read_bytes())

    def test_long_form_length_and_word_counts(self):
        data = json.loads((ROOT / 'metadata/long-form.json').read_text())
        self.assertEqual(data['minimum_characters'], 5000)
        self.assertEqual(len(data['records']), 12)
        for record in data['records']:
            text = (ROOT / record['path']).read_text()
            self.assertEqual(len(text), record['characters'])
            self.assertEqual(len(text.split()), record['words'])
            self.assertGreaterEqual(len(text), 5000)

    def test_current_edition_contains_prompt_text_not_source_filler(self):
        records = json.loads((ROOT / 'metadata/sources.json').read_text())
        new = {p: x for p, x in records.items() if x.get('edition') == '0.3.0'}
        self.assertEqual(len(new), 18)
        self.assertTrue(all(not path.endswith('.py.txt') for path in new))
        self.assertTrue(all(x['license'] == 'MIT' for x in new.values()))

    def test_historical_release_is_labeled(self):
        records = json.loads((ROOT / 'metadata/sources.json').read_text())
        old = [x for x in records.values() if x.get('historical_release')]
        self.assertEqual(len(old), 2)
        self.assertTrue(all(x['source_ref'] == '0.7.12' for x in old))
        self.assertTrue(all(x['source_commit'] == 'da254a10874d5ae05d104632d8cc090b71ce599d' for x in old))

    def test_edition_counts_match_inventory(self):
        edition = json.loads((ROOT / 'metadata/edition.json').read_text())
        records = json.loads((ROOT / 'metadata/sources.json').read_text())
        self.assertEqual(edition['added_files'], sum(x.get('edition') == edition['version'] for x in records.values()))
        self.assertEqual(edition['long_form_files'], 12)

    def test_documentation_links_and_animated_assets(self):
        result = subprocess.run([sys.executable, str(ROOT / 'tools/check_docs.py')], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('five animated GIFs', result.stdout)

    def test_new_project_license_notices(self):
        for name in ['BrowserUse', 'OpenHands', 'DeepAgents', 'DeerFlow', 'OpenDeepResearch']:
            self.assertIn('MIT License', (ROOT / 'licenses' / name / 'LICENSE').read_text())
        self.assertIn('MIT License', (ROOT / 'licenses/BrowserUse/release-0.7.12-LICENSE').read_text())

    def test_latest_batch_has_no_normalized_duplicates(self):
        records = json.loads((ROOT / 'metadata/sources.json').read_text())
        old_hashes = set()
        new_hashes = []
        for name in verify.providers():
            for path in (ROOT / name).rglob('*'):
                if not path.is_file():
                    continue
                relative = path.relative_to(ROOT).as_posix()
                digest = hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n').strip()).hexdigest()
                if records.get(relative, {}).get('edition') == '0.3.0':
                    new_hashes.append(digest)
                else:
                    old_hashes.add(digest)
        self.assertEqual(len(new_hashes), 18)
        self.assertEqual(len(set(new_hashes)), 18)
        self.assertFalse(old_hashes.intersection(new_hashes))

    def test_no_symlinks_or_empty_research(self):
        for name in verify.providers():
            self.assertTrue(any((ROOT / name).rglob('*')))
            self.assertFalse(any(p.is_symlink() for p in (ROOT / name).rglob('*')))

if __name__ == '__main__':
    unittest.main()
