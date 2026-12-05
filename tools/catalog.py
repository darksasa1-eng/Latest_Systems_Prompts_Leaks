import argparse
import collections
import csv
import difflib
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-12-05'
TEXT_EXTENSIONS = {'.md', '.txt', '.json', '.yaml', '.yml', '.py', '.js', '.mjs', '.ts', '.tsx', '.jsx', '.html', '.svg', '.xml', '.xsd', '.sh', '.jinja', ''}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def safe_path(relative):
    path = Path(relative)
    if path.is_absolute() or '..' in path.parts or not path.parts or path.parts[0] not in {'corpus', 'templates'}:
        raise ValueError('invalid corpus path')
    target = ROOT / path
    resolved = target.resolve()
    if not resolved.is_relative_to(ROOT.resolve()) or target.is_symlink():
        raise ValueError('path leaves the collection')
    return target

def clean(text):
    return ''.join(c for c in text if c in '\n\t' or not unicodedata.category(c).startswith('C'))

def records():
    return json.loads((ROOT / 'catalog/index.json').read_text())['records']

def content(record):
    if not record['text']:
        raise ValueError('record is a binary asset')
    path = safe_path(record['path'])
    if path.stat().st_size > 12 * 1024 * 1024:
        raise ValueError('record exceeds the text read limit')
    return path.read_text(encoding='utf-8')

def build():
    origins = json.loads((ROOT / 'catalog/open-source-origins.json').read_text())
    result = []
    for parent in ['corpus', 'templates']:
        for path in sorted((ROOT / parent).rglob('*')):
            if not path.is_file():
                continue
            relative = path.relative_to(ROOT).as_posix()
            safe_path(relative)
            data = path.read_bytes()
            if len(data) > 12 * 1024 * 1024:
                raise ValueError('individual file limit exceeded')
            parts = Path(relative).parts
            if parent == 'templates':
                kind, provider, category, license_name, authenticity = 'original-template', 'Original', parts[1], 'CC0-1.0', 'authored-template-not-a-leak'
            elif parts[1] == 'open-source':
                kind, provider, category, license_name, authenticity = 'open-source-prompt-code', parts[2], 'coding', 'Apache-2.0', 'public-source-not-runtime-attestation'
            else:
                kind, provider, category, license_name, authenticity = 'community-archive', parts[2], 'archive', 'CC0-1.0-collection-see-rights', 'unverified'
            is_text = path.suffix.lower() in TEXT_EXTENSIONS
            try:
                decoded = data.decode('utf-8') if is_text else ''
            except UnicodeDecodeError:
                decoded, is_text = '', False
            title = path.stem.replace('-', ' ').replace('_', ' ')
            if kind == 'open-source-prompt-code':
                title = path.name.removesuffix('.py.txt').replace('_', ' ').title()
            for line in (decoded[:32768].splitlines()[:100] if kind != 'open-source-prompt-code' and path.suffix.lower() in {'.md', '.txt'} else []):
                if re.match(r'^#{1,3} [^#]', line):
                    candidate = clean(line.lstrip('# ').strip())
                    if candidate:
                        title = candidate[:160]
                    break
            extension = path.suffix.lower() or '(none)'
            record_type = 'document' if extension in {'.md', '.txt', '.jinja'} else 'asset' if not is_text or extension in {'.svg', '.html'} else 'supporting-source'
            result.append({'id': digest(relative.encode())[:16], 'title': clean(title)[:160], 'path': relative, 'provider': provider, 'kind': kind, 'category': category, 'record_type': record_type, 'extension': extension, 'bytes': len(data), 'sha256': digest(data), 'text': is_text, 'captured_on': DATE, 'authenticity': authenticity, 'historical': any(x.lower() in {'old', 'archive', 'archived', 'historical'} for x in parts), 'license': license_name, **({'source_url': origins[relative]['url']} if relative in origins else {})})
    order = {'community-archive': 0, 'open-source-prompt-code': 1, 'original-template': 2}
    result.sort(key=lambda record: (order[record['kind']], record['provider'].casefold(), record['path']))
    counts = collections.Counter(x['kind'] for x in result)
    groups = collections.defaultdict(list)
    for record in result:
        groups[record['sha256']].append(record['id'])
    duplicates = [{'sha256': key, 'ids': ids} for key, ids in sorted(groups.items()) if len(ids) > 1]
    summary = {'version': 1, 'captured_on': DATE, 'records': len(result), 'bytes': sum(x['bytes'] for x in result), 'providers': len(set(x['provider'] for x in result if x['provider'] != 'Original')), 'kinds': dict(sorted(counts.items())), 'duplicate_groups': len(duplicates), 'documents': sum(x['record_type'] == 'document' for x in result), 'text_records': sum(x['text'] for x in result), 'historical_path_records': sum(x['historical'] for x in result)}
    (ROOT / 'catalog/index.json').write_text(json.dumps({'version': 1, 'captured_on': DATE, 'records': result}, indent=2, ensure_ascii=False) + '\n')
    (ROOT / 'catalog/stats.json').write_text(json.dumps(summary, indent=2) + '\n')
    (ROOT / 'catalog/duplicates.json').write_text(json.dumps(duplicates, indent=2) + '\n')
    fields = ['id', 'provider', 'kind', 'record_type', 'title', 'path', 'bytes', 'sha256', 'captured_on', 'authenticity', 'license']
    with (ROOT / 'catalog/index.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction='ignore')
        writer.writeheader()
        for record in result:
            row = {key: record[key] for key in fields}
            for key, value in row.items():
                if isinstance(value, str) and value.lstrip().startswith(('=', '+', '-', '@')):
                    row[key] = "'" + value
            writer.writerow(row)
    template = (ROOT / 'tools/browser.html').read_text()
    payload = json.dumps({'stats': summary, 'records': result}, ensure_ascii=True, separators=(',', ':')).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    assert template.count('__CATALOG_DATA__') == 1
    (ROOT / 'index.html').write_text(template.replace('__CATALOG_DATA__', payload))
    return summary

def verify():
    entries = records()
    listed = set()
    identities = set()
    for record in entries:
        if record['id'] != digest(record['path'].encode())[:16] or record['path'] in listed or record['id'] in identities:
            raise ValueError('invalid or duplicate record identity')
        listed.add(record['path'])
        identities.add(record['id'])
        data = safe_path(record['path']).read_bytes()
        if len(data) != record['bytes'] or digest(data) != record['sha256']:
            raise ValueError('content integrity check failed')
    actual = {p.relative_to(ROOT).as_posix() for parent in ['corpus', 'templates'] for p in (ROOT / parent).rglob('*') if p.is_file()}
    if actual != listed:
        raise ValueError('catalog/file inventory mismatch')
    return len(entries)

def select(identifier):
    found = [x for x in records() if x['id'] == identifier]
    if len(found) != 1:
        raise ValueError('unknown record ID')
    return found[0]

def main(argv=None):
    parser = argparse.ArgumentParser(description='Read-only prompt-archive search, integrity, and comparison tools')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('build')
    commands.add_parser('stats')
    commands.add_parser('verify')
    search = commands.add_parser('search')
    search.add_argument('query', nargs='?', default='')
    search.add_argument('--provider')
    search.add_argument('--kind', choices=['community-archive', 'open-source-prompt-code', 'original-template'])
    search.add_argument('--content', action='store_true')
    search.add_argument('--json', action='store_true')
    search.add_argument('--limit', type=int, default=20)
    show = commands.add_parser('show')
    show.add_argument('id')
    diff = commands.add_parser('diff')
    diff.add_argument('left')
    diff.add_argument('right')
    args = parser.parse_args(argv)
    if args.command == 'build':
        print(json.dumps(build(), indent=2))
    elif args.command == 'stats':
        print((ROOT / 'catalog/stats.json').read_text(), end='')
    elif args.command == 'verify':
        print(str(verify()) + ' records verified against SHA-256 and inventory')
    elif args.command == 'search':
        if not 1 <= args.limit <= 1000:
            raise ValueError('limit must be between 1 and 1000')
        query = args.query.casefold()
        matches = []
        for record in records():
            if args.provider and record['provider'].casefold() != args.provider.casefold():
                continue
            if args.kind and record['kind'] != args.kind:
                continue
            haystack = ' '.join(str(record[key]) for key in ['title', 'path', 'provider', 'kind', 'category'])
            if args.content and record['text']:
                haystack += '\n' + content(record)
            if query in haystack.casefold():
                matches.append(record)
                if len(matches) >= args.limit:
                    break
        if args.json:
            print(json.dumps(matches, indent=2, ensure_ascii=True))
        else:
            for record in matches:
                print(clean(record['id'] + '  ' + record['provider'] + '  ' + record['kind'] + '\n  ' + record['path']))
            print(str(len(matches)) + ' shown; results are capped by --limit')
    elif args.command == 'show':
        print(clean(content(select(args.id))), end='')
    elif args.command == 'diff':
        left, right = select(args.left), select(args.right)
        print(clean(''.join(difflib.unified_diff(content(left).splitlines(True), content(right).splitlines(True), fromfile=left['path'], tofile=right['path']))), end='')
    return 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, UnicodeError, json.JSONDecodeError):
        print('archive: operation failed; check command, record IDs, catalog, and file integrity', file=sys.stderr)
        sys.exit(2)
