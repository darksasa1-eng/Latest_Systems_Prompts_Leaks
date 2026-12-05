from html import unescape
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

def frames(path):
    data = path.read_bytes()
    if data[:6] not in [b'GIF87a', b'GIF89a'] or len(data) < 13:
        raise ValueError('invalid GIF header')
    offset = 13
    if data[10] & 128:
        offset += 3 * (2 ** ((data[10] & 7) + 1))
    count = 0
    def skip_blocks(position):
        while True:
            size = data[position]
            position += 1
            if size == 0:
                return position
            position += size
    while offset < len(data):
        block = data[offset]
        offset += 1
        if block == 0x3B:
            return count
        if block == 0x21:
            offset = skip_blocks(offset + 1)
        elif block == 0x2C:
            packed = data[offset + 8]
            offset += 9
            if packed & 128:
                offset += 3 * (2 ** ((packed & 7) + 1))
            offset = skip_blocks(offset + 1)
            count += 1
        else:
            raise ValueError('invalid GIF block')
    raise ValueError('missing GIF terminator')

def check():
    paths = [ROOT / 'README.md', ROOT / 'LONG_PROMPTS.md', ROOT / 'RESEARCH.md', ROOT / 'RIGHTS.md', ROOT / 'SECURITY.md', ROOT / 'CONTRIBUTING.md', ROOT / 'CHANGELOG.md', *sorted((ROOT / 'docs').glob('*.md'))]
    checked = 0
    for path in paths:
        text = path.read_text()
        for match in re.finditer(r'!?\[[^\]]*\]\(([^)]+)\)|(?:src|href)=["\x27]([^"\x27]+)["\x27]', text):
            target = unescape(match.group(1) or match.group(2))
            if target.startswith(('https:', 'http:', '#', 'mailto:')):
                continue
            resolved = (path.parent / target.split('#')[0]).resolve()
            if not resolved.is_relative_to(ROOT.resolve()) or not resolved.exists():
                raise ValueError('broken local documentation link')
            checked += 1
    readme = (ROOT / 'README.md').read_text()
    stats = json.loads((ROOT / 'metadata/stats.json').read_text())
    if f"{stats['files']:,}" not in readme or str(stats['provider_folders']) not in readme:
        raise ValueError('stale README totals')
    expected = ['hero.gif', 'provider-map.gif', 'long-form.gif', 'research-trail.gif', 'checks.gif']
    for name in expected:
        path = ROOT / 'docs/assets' / name
        if name not in readme or frames(path) < 2 or path.stat().st_size > 5 * 1024 * 1024:
            raise ValueError('missing, static, or oversized README animation')
    for path in [ROOT / 'docs/assets/social-preview.png', ROOT / 'docs/assets/collection-badges.svg']:
        if not path.is_file():
            raise ValueError('missing visual asset')
    return checked

if __name__ == '__main__':
    try:
        print(str(check()) + ' local documentation links checked; five animated GIFs and collection totals verified')
    except (ValueError, OSError, IndexError, json.JSONDecodeError):
        print('Documentation verification failed.', file=sys.stderr)
        sys.exit(2)
