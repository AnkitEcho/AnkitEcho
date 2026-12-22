"""Render the editable, dependency-free pixel lab banner from lab-config.json."""
from pathlib import Path
from html import escape
import json
import random
import textwrap

ROOT = Path(__file__).resolve().parents[1]
config = json.loads((ROOT / 'assets/lab-config.json').read_text(encoding='utf-8'))
parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="340" viewBox="0 0 480 170" role="img" aria-labelledby="title desc">',
         '<title id="title">AnkitEcho Night Lab</title><desc id="desc">A pixel-art desk under a night sky with a monitor, books and a little panda.</desc>']

def rect(x, y, w, h, color):
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')

def label(x, y, value, size, color, weight='normal'):
    parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="monospace" font-size="{size}" font-weight="{weight}">{escape(value)}</text>')

rect(0, 0, 480, 170, '#101725')
rect(4, 4, 472, 162, '#182337')
rect(8, 8, 464, 154, '#141d2e')
# The room, window and night sky.
rect(238, 8, 234, 126, '#202d43')
for x in range(244, 472, 18):
    rect(x, 8, 3, 126, '#243249')
rect(253, 16, 91, 66, '#0e182b')
rect(257, 20, 83, 57, '#243d63')
rng = random.Random(19)
for _ in range(24):
    rect(rng.randrange(259, 338), rng.randrange(22, 58), 1, 1, '#a6c8ec')
rect(312, 26, 10, 12, '#f6d796')
rect(310, 28, 14, 8, '#f6d796')
rect(317, 24, 8, 9, '#243d63')
rect(257, 64, 12, 13, '#192b45')
rect(269, 58, 13, 19, '#192b45')
rect(282, 68, 17, 9, '#192b45')
rect(299, 61, 12, 16, '#192b45')
rect(311, 66, 14, 11, '#192b45')
rect(325, 56, 15, 21, '#192b45')
rect(296, 19, 3, 60, '#101a2b')
rect(255, 47, 87, 3, '#101a2b')
rect(250, 79, 98, 4, '#45516a')
# Wall clock and shelf.
rect(427, 18, 19, 19, '#101725')
rect(430, 17, 13, 21, '#101725')
rect(429, 20, 15, 15, '#f0d5a2')
rect(432, 18, 9, 19, '#f0d5a2')
rect(436, 22, 2, 7, '#344055')
rect(437, 28, 5, 2, '#344055')
rect(387, 60, 76, 4, '#647084')
rect(390, 44, 5, 16, '#69b5ad')
rect(396, 40, 6, 20, '#e7b879')
rect(403, 46, 5, 14, '#8d92d8')
rect(410, 43, 5, 17, '#bf7891')
rect(422, 54, 20, 3, '#88b7c9')
rect(425, 50, 19, 3, '#dcaa70')
# Desk and monitor.
rect(238, 134, 234, 28, '#263044')
rect(238, 134, 234, 3, '#485269')
rect(267, 116, 190, 7, '#986449')
rect(267, 122, 190, 3, '#634434')
rect(278, 125, 6, 27, '#80543e')
rect(440, 125, 6, 27, '#80543e')
rect(332, 72, 70, 40, '#0b1220')
rect(335, 75, 64, 33, '#31435b')
rect(337, 77, 60, 29, '#102536')
rect(340, 80, 3, 2, '#e58183')
rect(345, 80, 3, 2, '#e6bd77')
rect(350, 80, 3, 2, '#6dcbb6')
label(340, 90, '> train.py', 5, '#8ce1c7')
rect(340, 94, 25, 1, '#539586')
rect(340, 98, 37, 1, '#539586')
rect(340, 102, 18, 1, '#e4b575')
rect(364, 112, 5, 3, '#53647b')
rect(355, 115, 23, 2, '#53647b')
rect(324, 117, 48, 2, '#b2a7a0')
# Lamp, plant and panda desk mascot.
rect(292, 88, 3, 26, '#7c8ca0')
rect(284, 86, 19, 4, '#efc578')
rect(287, 83, 13, 3, '#efc578')
rect(287, 113, 14, 3, '#7c8ca0')
rect(312, 107, 9, 9, '#b97a56')
rect(315, 98, 2, 10, '#65a992')
rect(309, 99, 7, 4, '#65a992')
rect(317, 95, 6, 5, '#75b99f')
rect(412, 104, 20, 12, '#e8e7d8')
rect(410, 102, 5, 5, '#333748')
rect(429, 102, 5, 5, '#333748')
rect(414, 107, 5, 4, '#333748')
rect(425, 107, 5, 4, '#333748')
rect(420, 112, 3, 2, '#333748')
# Left panel and typography.
rect(8, 8, 229, 154, '#141d2e')
rect(19, 20, 5, 5, '#80dbc0')
label(29, 25, config['title'], 8, '#80dbc0', 'bold')
label(19, 53, config['name'], 18, '#f4edda', 'bold')
label(19, 69, '@' + config['handle'], 8, '#9eabc1')
rect(19, 80, 191, 1, '#34425a')
label(19, 96, config['focus'], 8, '#c7d2e2')
rect(19, 108, 131, 15, '#233c3d')
rect(23, 113, 4, 4, '#80dbc0')
label(31, 118, config['status'], 6, '#a4e6cf', 'bold')
label(19, 148, 'ankit@night-lab:~$', 7, '#9eabc1')
rect(102, 142, 4, 7, '#80dbc0')
parts.append('</svg>')
(ROOT / 'assets/night-lab.svg').write_text(''.join(parts), encoding='utf-8')

for index, project in enumerate(config['projects']):
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="440" height="132" viewBox="0 0 440 132">']
    rect(0, 0, 440, 132, '#141d2e')
    rect(0, 0, 4, 132, '#80dbc0')
    rect(14, 23, 76, 76, '#22334b')
    if project['icon'] == 'target':
        for x, y, w, h in [(26,35,15,3),(26,35,3,15),(63,35,15,3),(75,35,3,15),
                            (26,72,3,15),(26,84,15,3),(75,72,3,15),(63,84,15,3),
                            (45,55,14,3),(50,50,3,14)]:
            rect(x, y, w, h, '#80dbc0')
    else:
        for row, pattern in enumerate(['01110','11011','10101','11011','01110']):
            for col, pixel in enumerate(pattern):
                if pixel == '1':
                    rect(27 + col * 10, 36 + row * 10, 8, 8, '#80dbc0')
    label(102, 22, f'PROJECT {index + 1:02}', 10, '#80dbc0', 'bold')
    label(102, 43, project['name'], 14, '#f4edda', 'bold')
    for line, value in enumerate(textwrap.wrap(project['description'], width=47)[:3]):
        label(102, 62 + line * 14, value, 11, '#b7c5d8')
    label(102, 119, project['stack'], 10, '#e7b879')
    parts.append('</svg>')
    (ROOT / f'assets/project-{index + 1}.svg').write_text(''.join(parts), encoding='utf-8')
