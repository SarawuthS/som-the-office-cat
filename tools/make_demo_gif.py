"""Render assets/demo.gif: Som going through every pose, as the pane draws it.

Usage: python3 tools/make_demo_gif.py
Needs Pillow and Playwright with a Chromium (or Chrome) browser. Each pose is
the picture the pane draws, with its SMIL animation stepped frame by frame.
"""
import io
import os
import sys

from PIL import Image, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(__file__))
import build_sprite as b  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'demo.gif')
SIZE = 256          # cat picture, pixels
STEP = 0.1          # seconds between frames
SECONDS = {'think': 2.0, 'read': 1.6, 'edit': 2.0, 'bash': 1.6, 'delegate': 1.6, 'done': 1.6, 'idle': 1.6,
           'glasses': 4.4, 'groom': 4.7, 'coffee': 7.2, 'stretch': 5.0, 'sleep': 6.0, 'wake': 2.7, 'alarm': 1.6}
LABELS = {
    'idle': 'idle', 'think': 'thinking', 'read': 'reading files', 'edit': 'editing code',
    'bash': 'running a command', 'delegate': 'subagent at work',
    'alarm': 'context nearly full!', 'done': 'done!',
    'glasses': 'waiting for you', 'groom': 'waiting for you', 'coffee': 'coffee break', 'stretch': 'stretching',
    'sleep': 'a long wait...', 'wake': 'you are back!',
}
BG = (246, 243, 238)
INK = (60, 52, 46)


FOUND = b.bodies()[0]


def svg(pose):
    if pose == 'alarm':
        body = b.layers(FOUND, 'edit', alarmed=True)
    elif pose in b.POSES:
        body = b.layers(FOUND, pose)
    else:
        body = b.layers(FOUND, 'idle', pose)
    return b.wrap(body, f' id="s" width="{SIZE}" height="{SIZE}"')


def font(px):
    for f in ('/System/Library/Fonts/Menlo.ttc', '/System/Library/Fonts/SFNSMono.ttf', 'DejaVuSansMono.ttf'):
        try:
            return ImageFont.truetype(f, px)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    frames = []
    label_font = font(16)
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:
            browser = p.chromium.launch(channel='chrome')
        page = browser.new_page(viewport={'width': SIZE, 'height': SIZE})
        for pose, secs in SECONDS.items():
            if pose not in b.POSES and pose != 'alarm' and pose not in FOUND:
                continue  # a character without that scene
            page.set_content(f'<body style="margin:0;background:rgb{BG}">{svg(pose)}</body>')
            page.evaluate('document.getElementById("s").pauseAnimations()')
            for i in range(round(secs / STEP)):
                page.evaluate(f'document.getElementById("s").setCurrentTime({i * STEP})')
                cat = Image.open(io.BytesIO(page.screenshot())).convert('RGB')
                frame = Image.new('RGB', (SIZE, SIZE + 32), BG)
                frame.paste(cat, (0, 0))
                d = ImageDraw.Draw(frame)
                w = d.textlength(LABELS[pose], font=label_font)
                d.text(((SIZE - w) / 2, SIZE + 6), LABELS[pose], fill=INK, font=label_font)
                frames.append(frame)
        browser.close()
    pal = [f.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for f in frames]
    pal[0].save(OUT, save_all=True, append_images=pal[1:], duration=int(STEP * 1000), loop=0, optimize=True)
    print('wrote', OUT, len(frames), 'frames', os.path.getsize(OUT), 'bytes')


if __name__ == '__main__':
    main()
