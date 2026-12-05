import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('prompt_runner', ROOT / 'tools/try_prompt.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)

class CommunityTests(unittest.TestCase):
    def records(self):
        return json.loads((ROOT / 'metadata/community-prompts.json').read_text())['records']

    def test_four_long_custom_prompts_explicitly_unrun(self):
        records = self.records()
        self.assertEqual(len(records), 4)
        self.assertEqual({r['provider'] for r in records}, {'Meta', 'Anthropic'})
        for record in records:
            text = (ROOT / record['path']).read_text()
            self.assertIn('/Community-Authored/', record['path'])
            self.assertEqual(record['classification'], 'community-authored')
            self.assertEqual(record['model_execution_status'], 'not-run')
            self.assertFalse(record['guaranteed_working'])
            self.assertGreater(len(text), 11000)
            self.assertEqual(len(text), record['characters'])
            self.assertEqual(len(text.split()), record['words'])
            self.assertEqual(hashlib.sha256(text.encode()).hexdigest(), record['sha256'])

    def test_custom_prompts_not_counted_as_vendor_sources(self):
        sources = json.loads((ROOT / 'metadata/sources.json').read_text())
        self.assertTrue(all(r['path'] not in sources for r in self.records()))
        edition = json.loads((ROOT / 'metadata/edition.json').read_text())
        self.assertEqual(edition['added_files'], 5)
        self.assertEqual(edition['community_authored_files'], 4)
        self.assertEqual(edition['total_added_prompt_files'], 9)

    def test_new_public_sources_classification_and_lengths(self):
        sources = json.loads((ROOT / 'metadata/sources.json').read_text())
        new = {p: r for p, r in sources.items() if r.get('edition') == '0.4.0'}
        self.assertEqual(len(new), 5)
        for path, record in new.items():
            self.assertIn('/Public-Source/', path)
            self.assertEqual(len((ROOT / path).read_text()), record['characters'])
            self.assertIn(record['source_commit'], record['url'])
            self.assertNotEqual(record['authenticity'], 'verified-runtime')
        meta = [r for r in new.values() if r['provider'] == 'Meta']
        self.assertEqual(len(meta), 2)
        self.assertTrue(all(r['license'] == 'Llama-2-Community' for r in meta))
        for name in ['NOTICE', 'Llama-2-LICENSE', 'USE_POLICY.md', 'LICENSE']:
            self.assertTrue((ROOT / 'licenses/MetaLlamaCookbook' / name).is_file())

    def test_classifier_templates_keep_variables_and_categories(self):
        from string import Template
        for version, count, prefix in [(1, 6, 'O'), (3, 14, 'S')]:
            text = (ROOT / f'Meta/Public-Source/2026-12-05/llama-guard-{version}-full-policy.template.txt').read_text()
            self.assertIn('$agent_type', text)
            self.assertIn('$conversations', text)
            self.assertNotIn('$categories', text)
            for i in range(1, count + 1):
                self.assertIn(f'{prefix}{i}: ', text)
            result = Template(text).substitute(agent_type='User', conversations='User: harmless $input')
            self.assertIn('User: harmless $input', result)
            self.assertNotIn('$agent_type', result)

    def test_sixteen_cases_are_rubrics_not_benchmark_results(self):
        cases = json.loads((ROOT / 'metadata/community-evaluation-cases.json').read_text())['cases']
        self.assertEqual(len(cases), 16)
        self.assertEqual(len({r['id'] for r in cases}), 16)
        for record in cases:
            self.assertEqual(record['model_execution_status'], 'not-run')
            self.assertIsNone(record['grade'])
            self.assertGreater(len(record['manual_acceptance_rubric']), 30)

    def test_payload_construction_is_offline(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'input.txt'
            path.write_text('Source S1: The total is 3. Return the total.')
            for record in self.records():
                backend = 'anthropic' if record['provider'] == 'Anthropic' else 'ollama'
                args = argparse.Namespace(prompt=record['path'], backend=backend, input_file=str(path), max_tokens=100, model='caller-selected-test-model')
                with patch.object(runner, 'urlopen', side_effect=AssertionError('Network not allowed')):
                    payload = runner.prepare(args)
                self.assertEqual(payload['model'], 'caller-selected-test-model')
                if backend == 'anthropic':
                    self.assertEqual(payload['system'], (ROOT / record['path']).read_text())
                else:
                    self.assertEqual(payload['messages'][0]['role'], 'system')
                    self.assertEqual(payload['messages'][0]['content'], (ROOT / record['path']).read_text())
                self.assertEqual(payload['messages'][-1]['content'], path.read_text())

    def test_runner_dry_run_is_explicit(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'input.txt'
            path.write_text('Summarize source S1: the answer is 3.')
            result = subprocess.run([sys.executable, str(ROOT / 'tools/try_prompt.py'), '--backend', 'ollama', '--model', 'caller-selected-test-model', '--prompt', self.records()[2]['path'], '--input-file', str(path)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(result.stdout)
            self.assertEqual(data['status'], 'dry-run-only')
            self.assertFalse(data['model_inference_performed'])

    def test_backend_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'input.txt'
            path.write_text('Task')
            args = argparse.Namespace(prompt=self.records()[0]['path'], backend='ollama', input_file=str(path), max_tokens=100, model='test')
            with self.assertRaises(ValueError):
                runner.prepare(args)

if __name__ == '__main__':
    unittest.main()
