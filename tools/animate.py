from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json
import textwrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/assets'
STATS = json.loads((ROOT / 'metadata/stats.json').read_text())
RESEARCH = json.loads((ROOT / 'metadata/research.json').read_text())
NORMAL = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'

def font(size, style='normal'):
    return ImageFont.truetype({'normal': NORMAL, 'bold': BOLD, 'mono': MONO}[style], size)

def save(name, frames, duration):
    frames[0].save(OUT / name, save_all=True, append_images=frames[1:], duration=duration, loop=0, disposal=2, optimize=True)

def folder(draw, x, y, color):
    draw.rounded_rectangle((x, y, x+15, y+7), radius=2, fill=color)
    draw.rounded_rectangle((x, y+4, x+28, y+23), radius=3, fill=color)

frames = []
names = ['Anthropic', 'Cursor', 'Google', 'OpenAI', 'Cline', 'RooCode']
for index in range(36):
    image = Image.new('RGB', (1440, 430), '#0f1b2b')
    d = ImageDraw.Draw(image)
    for x in range(0, 1440, 32):
        for y in range(0, 430, 32):
            d.point((x, y), '#2d405a')
    d.text((57, 36), 'PUBLIC PROMPT FILES / PINNED SOURCE / PROVIDER FIRST', font=font(12, 'mono'), fill='#b6c7dd')
    d.text((52, 85), 'Latest Systems', font=font(62, 'bold'), fill='#f0f5fc')
    d.text((52, 166), 'Prompts Leaks.', font=font(62, 'bold'), fill='#f0f5fc')
    d.text((57, 269), 'Open a provider. Read the prompts.', font=font(23), fill='#e6bc8d')
    d.text((59, 340), '23 PROVIDER FOLDERS   /   106 NEW RESEARCH FILES', font=font(13, 'mono'), fill='#9bb1cd')
    d.rounded_rectangle((922, 49, 1384, 369), radius=13, fill='#172a41', outline='#3d536f')
    d.text((948, 69), 'REPOSITORY ROOT', font=font(10, 'mono'), fill='#839bb9')
    for n, name in enumerate(names):
        y = 105+n*40
        if n == index//6:
            d.rounded_rectangle((937, y-4, 1367, y+31), radius=5, fill='#2c4564')
        folder(d, 951, y+3, '#e3ba88')
        d.text((994, y+4), name+'/', font=font(15, 'mono'), fill='#dbe6f3')
        d.text((1292, y+5), str(STATS['provider_counts'][name]), font=font(13, 'mono'), fill='#a2b7d2')
    d.line((57, 400, 1380, 400), fill='#314963', width=2)
    x = 57+int(index/35*1120)
    d.line((x, 400, min(x+200, 1380), 400), fill='#e6bc8d', width=3)
    frames.append(image)
save('hero.gif', frames, 125)

examples = [
    'Cline/2026-12-05/system-prompt-act.md',
    'Continue/2026-12-05/default_agent_system_message.md',
    'OpenCode/2026-12-05/system.txt',
    'Goose/2026-12-05/system.md'
]
frames = []
for relative in examples:
    image = Image.new('RGB', (1200, 610), '#0f1b2b')
    d = ImageDraw.Draw(image)
    d.text((32, 27), 'DIRECT FOLDER BROWSING / ACTUAL STORED FILE EXCERPTS', font=font(12, 'mono'), fill='#e6bc8d')
    d.rounded_rectangle((24, 64, 285, 579), radius=10, fill='#172a41', outline='#3d536f')
    d.rounded_rectangle((305, 64, 1176, 579), radius=10, fill='#142337', outline='#3d536f')
    for i, name in enumerate(['Anthropic', 'Cursor', 'Google', 'OpenAI', 'Cline', 'Continue', 'Goose', 'OpenCode', 'RooCode']):
        y=90+i*48
        if relative.split('/')[0]==name:
            d.rounded_rectangle((36,y-5,272,y+31),radius=5,fill='#2c4564')
        folder(d,49,y,'#e3ba88')
        d.text((91,y+3),name+'/',font=font(14,'mono'),fill='#dbe6f3')
    y=91
    for line in textwrap.wrap(relative,width=87):
        d.text((331,y),line,font=font(13,'mono'),fill='#c4d5e9');y+=21
    d.line((331,y+13,1145,y+13),fill='#3d536f')
    y+=41
    for line in (ROOT/relative).read_text().splitlines():
        for wrapped in textwrap.wrap(line,width=91) or ['']:
            if y>520:break
            d.text((331,y),wrapped,font=font(12,'mono'),fill='#9fb7d3');y+=19
        if y>520:break
    d.text((332,550),'Stored public text. Never executed. See source metadata for representation.',font=font(10,'mono'),fill='#e6bc8d')
    frames.append(image)
save('folders.gif',frames,2300)

frames=[]
for active in range(7):
    image=Image.new('RGB',(1200,600),'#0f1b2b');d=ImageDraw.Draw(image)
    d.text((37,29),'NEW RESEARCH / PUBLIC SOURCE SNAPSHOT',font=font(12,'mono'),fill='#e6bc8d')
    d.text((34,64),'Real files. Clear provenance.',font=font(35,'bold'),fill='#edf4fc')
    d.text((38,119),'Captured 2026-12-05 / seven public projects / 106 added files',font=font(13),fill='#99b0cc')
    for i,row in enumerate(RESEARCH):
        y=164+i*48
        if active==i:d.rounded_rectangle((29,y-4,1170,y+35),radius=6,fill='#2c4564')
        d.text((48,y+3),row['project'],font=font(16,'mono'),fill='#e5edf8')
        d.text((280,y+5),row['repository'].split('github.com/')[1],font=font(12,'mono'),fill='#9db5d2')
        d.text((735,y+5),row['commit'][:12],font=font(12,'mono'),fill='#9db5d2')
        d.text((1030,y+3),str(row['added_files'])+' files',font=font(14,'mono'),fill='#e6bc8d')
    d.text((40,540),'37 prompt-text files + 47 extracted/assembled sections + 22 source copies',font=font(12,'mono'),fill='#a7bfd9')
    d.text((40,567),'Public source content is not proof of current runtime deployment.',font=font(11),fill='#7f9bbd')
    frames.append(image)
save('research.gif',frames,1300)
print('Created provider-first header, stored-file excerpts, and research animations.')
