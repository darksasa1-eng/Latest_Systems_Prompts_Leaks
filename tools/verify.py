import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

def providers():
    return json.loads((ROOT / 'metadata/providers.json').read_text())

def file_info(path):
    data = path.read_bytes()
    return {'path': path.relative_to(ROOT).as_posix(), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}

def current():
    entries = []
    for name in providers():
        if '/' in name or name in {'.', '..'}:
            raise ValueError('invalid provider folder')
        folder = ROOT / name
        if not folder.is_dir() or folder.is_symlink():
            raise ValueError('missing or unsafe provider folder')
        for path in sorted(folder.rglob('*')):
            if path.is_symlink():
                raise ValueError('symlinks are not allowed in stored data')
            if path.is_file():
                if not path.resolve().is_relative_to(ROOT.resolve()):
                    raise ValueError('file leaves repository')
                entries.append(file_info(path))
    return entries

def build():
    entries = current()
    sources = json.loads((ROOT / 'metadata/sources.json').read_text())
    research = json.loads((ROOT / 'metadata/research.json').read_text())
    counts = Counter(x['path'].split('/')[0] for x in entries)
    hashes = Counter(x['sha256'] for x in entries)
    summary = {'captured_on': '2026-12-05', 'provider_folders': len(providers()), 'files': len(entries), 'bytes': sum(x['bytes'] for x in entries), 'base_snapshot_files': 2325, 'existing_attributed_files': 17, 'new_researched_files': sum(x['added_files'] for x in research), 'new_research_projects': len(research), 'community_authored_files': len(json.loads((ROOT / 'metadata/community-prompts.json').read_text())['records']), 'new_research_representations': dict(sorted(Counter(x['representation'] for p, x in sources.items() if '/2026-12-05/' in p).items())), 'provider_counts': dict(sorted(counts.items())), 'identical_byte_duplicate_groups': sum(x > 1 for x in hashes.values())}
    (ROOT / 'metadata/inventory.json').write_text(json.dumps({'version': 2, 'files': entries}, indent=2) + '\n')
    (ROOT / 'metadata/stats.json').write_text(json.dumps(summary, indent=2) + '\n')
    return summary

def verify():
    stored = json.loads((ROOT / 'metadata/inventory.json').read_text())
    if stored['version'] != 2 or stored['files'] != current():
        raise ValueError('inventory, size, or hash mismatch')
    known = {x['path'] for x in stored['files']}
    base = json.loads((ROOT / 'metadata/base-inventory.json').read_text())
    if len(base) != 2325 or len({x['path'] for x in base}) != 2325:
        raise ValueError('base snapshot coverage mismatch')
    for record in base:
        if record['path'] not in known or file_info(ROOT / record['path'])['sha256'] != record['stored_sha256']:
            raise ValueError('base snapshot file missing or altered')
    sources = json.loads((ROOT / 'metadata/sources.json').read_text())
    for path, info in sources.items():
        if path not in known or not info['url'].startswith('https://github.com/') or info['source_commit'] not in info['url']:
            raise ValueError('invalid attributed source metadata')
        if info['classification'] not in {'published-open-source', 'open-source-prompt-code', 'published-source-available'}:
            raise ValueError('invalid source classification')
    return len(known)

def main():
    parser = argparse.ArgumentParser(description='Verify stored prompt-file coverage and SHA-256 integrity without executing data')
    parser.add_argument('--rebuild', action='store_true')
    args = parser.parse_args()
    if args.rebuild:
        print(json.dumps(build(), indent=2))
    else:
        print(str(verify()) + ' files verified; provider folders, base coverage, and attributed sources checked')

if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, json.JSONDecodeError):
        print('Verification failed. Review inventory, source metadata, and stored files.', file=sys.stderr)
        sys.exit(2)
