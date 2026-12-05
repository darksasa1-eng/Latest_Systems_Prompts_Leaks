from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
assets = root / 'docs/assets'
shots = root / '.cache/captures'
font_path = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
bold_path = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
mono_path = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

def font(size, mode='normal'):
    return ImageFont.truetype({'normal': font_path, 'bold': bold_path, 'mono': mono_path}[mode], size)

def save(name, images, durations):
    images[0].save(assets / name, save_all=True, append_images=images[1:], duration=durations, loop=0, optimize=True, disposal=2)

for label in ['browse', 'templates']:
    records = json.loads((shots / (label + '.json')).read_text())
    frames = []
    for record in records:
        image = Image.open(shots / record['file']).convert('RGB')
        image.thumbnail((1200, 1200), Image.Resampling.LANCZOS)
        frames.append(image)
    save(label + '.gif', frames, [x['duration'] for x in records])

stats = json.loads((root / 'catalog/stats.json').read_text())
frames = []
for i in range(30):
    image = Image.new('RGB', (1440, 430), '#14253b')
    draw = ImageDraw.Draw(image)
    for x in range(0, 1440, 36):
        for y in range(0, 430, 36):
            draw.ellipse((x, y, x+1, y+1), fill='#314561')
    draw.text((62, 39), 'LATEST SYSTEMS PROMPTS LEAKS', font=font(12, 'mono'), fill='#b6c9e5')
    draw.text((58, 82), 'Behind the interface.', font=font(63, 'bold'), fill='#f2f5fa')
    draw.text((63, 177), 'A searchable field guide to system prompts and agent instructions.', font=font(22), fill='#b8c9df')
    labels = [(62, '2,351', 'INDEXED RECORDS'), (365, '18', 'PROVIDER GROUPS'), (665, '48', 'ORIGINAL TEMPLATES')]
    for x, value, caption in labels:
        draw.text((x, 248), value, font=font(43, 'mono'), fill='#ffd1b7' if x == 665 else '#d7e3ff')
        draw.text((x+2, 312), caption, font=font(11, 'mono'), fill='#91a9ca')
    draw.rounded_rectangle((1050, 235, 1375, 338), radius=9, fill='#213853', outline='#3d5676')
    draw.text((1073, 252), 'SNAPSHOT / 2026-12-05', font=font(12, 'mono'), fill='#d3def0')
    draw.text((1073, 284), 'Public archive. Explicit labels.', font=font(13), fill='#a3b8d5')
    draw.text((64, 379), 'SEARCH     COMPARE     VERIFY     REUSE RESPONSIBLY', font=font(12, 'mono'), fill='#a9bedb')
    draw.line((64, 411, 1374, 411), fill='#354d6b', width=2)
    start = 64 + int(i/29*1110)
    draw.line((start, 411, min(start+200, 1374), 411), fill='#f6ba98', width=3)
    frames.append(image)
save('hero.gif', frames, [120] * len(frames))

commands = [['stats'], ['search', 'concurrency', '--kind', 'original-template'], ['verify']]
frames = []
for command in commands:
    result = subprocess.run([sys.executable, 'tools/catalog.py', *command], cwd=root, capture_output=True, text=True)
    image = Image.new('RGB', (1200, 540), '#14253b')
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((22, 18, 1177, 519), radius=12, fill='#1a304b', outline='#3c5372')
    draw.text((49, 41), 'ARCHIVE TOOLS / ACTUAL CLI OUTPUT', font=font(12, 'mono'), fill='#ffc5a5')
    draw.text((49, 87), '$ python tools/catalog.py ' + ' '.join(command), font=font(14, 'mono'), fill='#e5edf8')
    y = 137
    for line in (result.stdout + result.stderr).splitlines()[:17]:
        draw.text((49, y), line[:113], font=font(13, 'mono'), fill='#a9bfdc')
        y += 20
    draw.text((49, 483), 'Read-only operations / SHA-256 validates local integrity, not authenticity', font=font(11, 'mono'), fill='#ffc5a5')
    frames.append(image)
save('tools.gif', frames, [2600, 2600, 2600])
print('Created four animated README assets from the actual catalog and CLI.')
