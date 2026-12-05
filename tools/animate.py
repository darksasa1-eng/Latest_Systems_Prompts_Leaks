from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import hashlib
import json
import subprocess
import sys
import textwrap

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/assets'
OUT.mkdir(parents=True, exist_ok=True)
STATS = json.loads((ROOT / 'metadata/stats.json').read_text())
EDITION = json.loads((ROOT / 'metadata/edition.json').read_text())
LONG = json.loads((ROOT / 'metadata/long-form.json').read_text())['records']
SOURCES = json.loads((ROOT / 'metadata/sources.json').read_text())
BG, PANEL, LINE = '#0b1014', '#141d24', '#2a3742'
WHITE, MUTED, GREEN, LILAC, ORANGE = '#eff3f0', '#91a2aa', '#d0ff91', '#b5b6ff', '#ffc09b'
FONTS = {'normal': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 'bold': '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 'mono': '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'}

def font(size, style='normal'):
    return ImageFont.truetype(FONTS[style], size)

def canvas(w, h):
    image = Image.new('RGB', (w, h), BG)
    return image, ImageDraw.Draw(image)

def caps(d, x, y, text, color=MUTED, size=12):
    d.text((x, y), text, font=font(size, 'mono'), fill=color)

def save(name, frames, duration):
    frames[0].save(OUT / name, save_all=True, append_images=frames[1:], duration=duration, loop=0, disposal=2, optimize=True)

def icon(d, x, y, color):
    d.rounded_rectangle((x, y, x+16, y+8), radius=2, fill=color)
    d.rounded_rectangle((x, y+5, x+28, y+24), radius=3, fill=color)

frames = []
for step in range(32):
    image, d = canvas(1600, 650)
    for x in range(0, 1600, 48):
        for y in range(0, 650, 48):
            d.point((x, y), fill='#23313a')
    d.rounded_rectangle((48, 38, 57, 63), radius=2, fill=GREEN)
    d.rounded_rectangle((63, 45, 72, 63), radius=2, fill=LILAC)
    caps(d, 91, 44, 'LATEST SYSTEMS PROMPTS LEAKS', WHITE, 13)
    caps(d, 1301, 44, 'EDITION / '+EDITION['version'], GREEN, 12)
    d.text((46, 128), 'Read the layer', font=font(78, 'bold'), fill=WHITE)
    d.text((46, 226), 'behind the answer.', font=font(78, 'bold'), fill=GREEN)
    d.text((53, 350), 'System prompts. Agent workflows.', font=font(24), fill='#b3c1c7')
    d.text((53, 389), 'Public research, organized to be read.', font=font(24), fill='#b3c1c7')
    caps(d, 1087, 117, 'ANATOMY OF AN AGENT', MUTED, 11)
    for n, (title, detail) in enumerate([('ROLE', 'What the agent is here to do'), ('TOOLS', 'How actions are described'), ('MEMORY', 'What context carries forward'), ('OUTPUT', 'How a response takes shape')]):
        y = 157+n*76
        active = n == step//8
        d.rounded_rectangle((1084, y, 1537, y+61), radius=10, fill='#203026' if active else PANEL, outline='#617b47' if active else LINE)
        caps(d, 1101, y+13, f'0{n+1}', GREEN if active else '#60757e', 13)
        d.text((1145, y+9), title, font=font(15, 'bold'), fill=WHITE)
        d.text((1145, y+34), detail, font=font(11), fill=MUTED)
        if active:
            x = 1098+int((step%8)/7*414)
            d.line((1098, y+57, x, y+57), fill=GREEN, width=2)
    d.line((52, 492, 1537, 492), fill=LINE, width=1)
    stats = [(str(STATS['provider_folders']), 'PROVIDER FOLDERS'), (f"{STATS['files']:,}", 'STORED FILES'), (str(STATS['new_researched_files']), 'PUBLIC-SOURCE ADDITIONS'), (str(len(LONG)), 'PUBLIC LONG-FORM SELECTIONS')]
    for n, (value, label) in enumerate(stats):
        x=54+n*383
        d.text((x, 521), value, font=font(41, 'mono'), fill=WHITE if n!=3 else LILAC)
        caps(d, x, 583, label, MUTED, 11)
    frames.append(image)
save('hero.gif', frames, 150)

social = Image.new('RGB', (1280, 640), BG)
social.paste(frames[0].resize((1280,520),Image.Resampling.LANCZOS),(0,35))
sd=ImageDraw.Draw(social)
caps(sd,44,591,'PUBLIC SOURCE / PINNED COMMITS / PROVIDER FOLDERS / LONG-FORM READING',GREEN,11)
social.save(OUT/'social-preview.png',optimize=True)

items=list(STATS['provider_counts'].items());frames=[]
for active in range(14):
    image,d=canvas(1440,700)
    caps(d,44,29,'THE DIRECTORY / FILES FIRST',GREEN)
    d.text((40,62),'28 folders. No wrapper.',font=font(42,'bold'),fill=WHITE)
    d.text((44,125),'Actual provider labels and stored file counts from the inventory.',font=font(16),fill=MUTED)
    for i,(name,count) in enumerate(items):
        col=i%4;row=i//4;x=43+col*348;y=185+row*62
        selected=i in [active,active+14]
        d.rounded_rectangle((x,y,x+329,y+49),radius=8,fill='#223028' if selected else PANEL,outline='#68804d' if selected else LINE)
        icon(d,x+13,y+12,GREEN if selected else '#607682')
        d.text((x+54,y+15),name,font=font(12,'mono'),fill=WHITE)
        text=str(count);width=d.textlength(text,font=font(11,'mono'))
        d.text((x+310-width,y+16),text,font=font(11,'mono'),fill=GREEN if selected else MUTED)
    caps(d,45,656,'COUNTS INCLUDE SUPPORTING FILES. PUBLIC COPIES ARE NOT AUTHENTICITY ATTESTATIONS.',MUTED,10)
    frames.append(image)
save('provider-map.gif',frames,300)

ordered=sorted(LONG,key=lambda r:(r.get('historical_release',False),-r['characters']));frames=[]
for record in ordered:
    image,d=canvas(1440,700);historical=record.get('historical_release',False)
    caps(d,43,29,'THE LONG-FORM SHELF / MEASURED, NOT PADDED',GREEN)
    d.text((39,65),'Long reads. Real source.',font=font(43,'bold'),fill=WHITE)
    project=record['provider'];title=Path(record['path']).stem.replace('_',' ').replace('-',' ')
    d.rounded_rectangle((42,145,665,638),radius=13,fill=PANEL,outline=LINE)
    caps(d,66,170,'VERSIONED REFERENCE / 0.7.12' if historical else 'PUBLIC SOURCE / CHECKED 2026-12-05',ORANGE if historical else GREEN,11)
    d.text((63,218),project,font=font(30,'bold'),fill=WHITE)
    y=271
    for line in textwrap.wrap(title,width=40):d.text((66,y),line,font=font(18),fill='#b5c4cc');y+=29
    d.text((61,359),f"{record['characters']:,}",font=font(68,'mono'),fill=GREEN if not historical else ORANGE)
    caps(d,67,447,'UNICODE CHARACTERS',MUTED,12)
    d.text((66,492),f"{record['words']:,} words / not model tokens",font=font(17),fill='#b5c4cc')
    caps(d,66,562,'SOURCE COMMIT',MUTED,10);caps(d,66,585,record['source_commit'][:16],LILAC,13)
    d.rounded_rectangle((689,145,1397,638),radius=13,fill='#10181f',outline=LINE)
    caps(d,711,171,'STORED TEXT EXCERPT / NEVER EXECUTED',MUTED,11)
    y=218
    for line in (ROOT/record['path']).read_text().splitlines():
        for wrapped in textwrap.wrap(line,width=74) or ['']:
            if y>585:break
            d.text((713,y),wrapped,font=font(12,'mono'),fill='#9cafbc');y+=20
        if y>585:break
    caps(d,45,662,'PROMPTS, SECTIONS, AND HISTORICAL RELEASES ARE LABELED SEPARATELY. READ THE SOURCE NOTES.',MUTED,10)
    frames.append(image)
save('long-form.gif',frames,1900)

frames=[]
for project in ['BrowserUse','OpenHands','DeepAgents','DeerFlow','OpenDeepResearch']:
    path,meta=next((p,m) for p,m in SOURCES.items() if m.get('edition')=='0.3.0' and m['provider']==project and not m.get('historical_release'))
    sha=hashlib.sha256((ROOT/path).read_bytes()).hexdigest();image,d=canvas(1440,610)
    caps(d,45,29,'RESEARCH TRAIL / EVERY FILE HAS A CONTEXT',GREEN)
    d.text((40,65),'Follow the evidence.',font=font(45,'bold'),fill=WHITE)
    d.text((45,137),project+' / MIT / public-source snapshot',font=font(19),fill='#b2c2cb')
    rows=[('01  PUBLIC SOURCE',meta['url'].split('/blob/')[0]),('02  PINNED REVISION',meta['source_commit']),('03  STORED FILE',path),('04  LOCAL SHA-256',sha),('05  REPRESENTATION',meta['representation'])]
    for i,(label,value) in enumerate(rows):
        y=200+i*66;d.rounded_rectangle((43,y,1395,y+54),radius=7,fill=PANEL,outline=LINE)
        caps(d,60,y+19,label,GREEN if i==4 else MUTED,11)
        d.text((321,y+18),value,font=font(12,'mono'),fill=LILAC if i==1 else WHITE)
    caps(d,46,563,'A PINNED SOURCE IS NOT PROOF OF CURRENT HOSTED DEPLOYMENT. HASHES CHECK LOCAL CONSISTENCY.',MUTED,10)
    frames.append(image)
save('research-trail.gif',frames,1900)

if not (OUT/'checks.gif').exists():
    empty,_=canvas(1200,500);copy=empty.copy();ImageDraw.Draw(copy).point((1,1),fill=GREEN);save('checks.gif',[empty,copy],500)
frames=[]
commands=[[sys.executable,'tools/verify.py'],[sys.executable,'-m','unittest','discover','-s','tests','-q']]
for command in commands:
    result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    if result.returncode:raise SystemExit(result.stdout+result.stderr)
    image,d=canvas(1440,520);caps(d,45,28,'CHECKS YOU CAN RUN / ACTUAL CLI OUTPUT',GREEN)
    d.rounded_rectangle((33,74,1406,478),radius=12,fill=PANEL,outline=LINE)
    display='$ python '+' '.join(command[1:]);d.text((58,105),display,font=font(16,'mono'),fill=WHITE)
    y=166
    for line in (result.stdout+result.stderr).splitlines()[:12]:
        for wrapped in textwrap.wrap(line,width=116) or ['']:
            d.text((58,y),wrapped,font=font(14,'mono'),fill='#a8bfcb');y+=26
    caps(d,59,436,'EXIT 0 / NO PROVIDER CODE IMPORTED OR EXECUTED',GREEN,12);frames.append(image)
save('checks.gif',frames,[3200,3200])

svg='<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="42" viewBox="0 0 1080 42"><rect width="1080" height="42" rx="8" fill="#141d24"/>'
for x,label,value in [(20,'PROVIDERS',str(STATS['provider_folders'])),(270,'FILES',f"{STATS['files']:,}"),(492,'RESEARCHED',str(STATS['new_researched_files'])),(790,'LONG READS',str(len(LONG)))]:
    svg+=f'<text x="{x}" y="26" font-family="monospace" font-size="13" fill="#91a2aa">{label}</text><text x="{x+len(label)*9+18}" y="26" font-family="monospace" font-size="15" fill="#d0ff91">{value}</text>'
svg+='</svg>'
(OUT/'collection-badges.svg').write_text(svg+'\n')
for old in ['folders.gif','research.gif']:(OUT/old).unlink(missing_ok=True)
print('Created five coherent animated GIFs, collection badges, and a social-preview PNG.')
