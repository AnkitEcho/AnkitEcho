"""Render the editable terminal profile from the portrait and profile JSON."""
from pathlib import Path
from html import escape
import json
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
config = json.loads((ROOT / 'assets/profile.json').read_text(encoding='utf-8'))
fields = {key: value for section in config['sections'] for key, value in section['fields']}
source = (ROOT / 'assets/portrait-ascii.txt').read_text(encoding='utf-8-sig').splitlines()
source = [line for line in source if line.strip()]
left = min(len(line) - len(line.lstrip()) for line in source)
right = max(len(line.rstrip()) for line in source)
source = [line[left:right].ljust(right - left) for line in source]

# Average character density over each tile to fit the portrait beside the text.
ramp = ' .:-=+*#%@'
density = {c: i for i, c in enumerate(ramp)}
density.update({'@': 9, '%': 8, '#': 7})
cols, rows = 43, 31
height, width = len(source), len(source[0])
art = []
for y in range(rows):
    line = ''
    for x in range(cols):
        tile = [density.get(source[sy][sx], 0)
                for sy in range(y * height // rows, max(y * height // rows + 1, (y + 1) * height // rows))
                for sx in range(x * width // cols, max(x * width // cols + 1, (x + 1) * width // cols))]
        line += ramp[round(sum(tile) / len(tile))]
    art.append(line)

svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="CANVAS_HEIGHT" viewBox="0 0 960 CANVAS_HEIGHT" role="img" aria-labelledby="title desc">',
       f'<title id="title">{escape(config["handle"])} terminal profile</title><desc id="desc">ASCII portrait beside the profile, tools and contact details.</desc>',
       '<rect width="960" height="CANVAS_HEIGHT" rx="12" fill="#161b22"/>',
       '<g font-family="Consolas, Liberation Mono, monospace" font-size="13" xml:space="preserve">']

text_baselines = []

def text(x, y, value, color):
    text_baselines.append(y)
    svg.append(f'<text x="{x}" y="{y}" fill="{color}">{escape(value)}</text>')

x, y = 370, 30
text(x, y, config['handle'] + '@profile ' + '─' * 53, '#b9c4ce')
y += 20
for section in config['sections']:
    text(x, y, '· ' + section['title'] + ' ' + '─' * (52 - len(section['title'])), '#b9c4ce')
    y += 20
    for key, value in section['fields']:
        text(x, y, '· ', '#738398')
        text(x + 16, y, key + ':', '#ffa657')
        start = 16 + (len(key) + 1) * 7.8
        end = 64 * 7.8 - len(value) * 7.8
        if end > start + 12:
            text(x + round(start) + 8, y, '·' * max(1, int((end - start - 12) / 7.8)), '#738398')
        text(x + round(end), y, value, '#a5d6ff')
        y += 18
    y += 11

# Match the first and last portrait baselines to the profile text.
last_baseline = max(text_baselines)
for i, line in enumerate(art):
    text(16, 30 + round(i * (last_baseline - 30) / (rows - 1)), line, '#b9c4ce')
canvas_height = last_baseline + 20
svg.append('</g></svg>')
(ROOT / 'assets/terminal-profile.svg').write_text(''.join(svg).replace('CANVAS_HEIGHT', str(canvas_height)), encoding='utf-8')

# Keep the GitHub-rendered links and image description in sync with the JSON.
links = []
for section in config['sections']:
    if section['title'].casefold() != 'contact':
        continue
    for key, value in section['fields']:
        if '@' in value and '://' not in value:
            url = 'mailto:' + quote(value, safe='@._+-')
        elif value.startswith(('https://', 'http://')):
            url = value
        elif value.startswith(('github.com/', 'linkedin.com/', 'www.linkedin.com/')):
            url = 'https://' + value
        else:
            continue
        links.append(f'[{key}]({url})')

description = ' · '.join(fields[k] for k in ('Name', 'Education', 'Focus') if k in fields)
block = ('<!-- profile:begin -->\n'
         f'<img src="assets/terminal-profile.svg" width="100%" alt="{escape(description, quote=True)}" />\n')
if links:
    block += '\n**' + ' · '.join(links) + '**\n'
block += '<!-- profile:end -->'
readme_path = ROOT / 'README.md'
readme = readme_path.read_text(encoding='utf-8')
begin, end = '<!-- profile:begin -->', '<!-- profile:end -->'
if begin not in readme or end not in readme:
    raise ValueError('README.md must contain profile:begin and profile:end markers')
before, rest = readme.split(begin, 1)
_, after = rest.split(end, 1)
readme_path.write_text(before + block + after, encoding='utf-8')
