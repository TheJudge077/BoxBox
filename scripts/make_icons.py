# Generates the Formation Lap icon set (PWA + Android launcher) with Pillow.
import os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = sys.argv[1]
RED, WHITE, INK = (212, 17, 27), (255, 255, 255), (21, 22, 26)

def art(size, pad=0.0, bg=RED):
    S = 1024
    im = Image.new('RGBA', (S, S), bg)
    d = ImageDraw.Draw(im)
    inner = int(S * pad)
    # kerb stripe along the bottom
    y0 = int(S * 0.74)
    w = (S - 2 * inner) // 8
    for i in range(8):
        d.rectangle([inner + i * w, y0, inner + (i + 1) * w, y0 + int(S * 0.07)], fill=WHITE if i % 2 == 0 else INK)
    f = ImageFont.truetype(FONT, int(S * (0.46 - pad * 0.6)))
    try: f.set_variation_by_name('Bold')
    except Exception: pass
    t = 'FL'
    bb = d.textbbox((0, 0), t, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x = (S - tw) // 2 - bb[0]; y = int(S * 0.40) - th // 2 - bb[1]
    # slanted lettering: draw on a layer and shear it
    layer = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((x, y), t, font=f, fill=WHITE)
    layer = layer.transform((S, S), Image.AFFINE, (1, 0.2, -S * 0.08, 0, 1, 0), Image.BICUBIC)
    im.alpha_composite(layer)
    return im.resize((size, size), Image.LANCZOS)

def save(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True); im.save(path)

for s in (192, 512):
    save(art(s), f'{ROOT}/www/icons/icon-{s}.png')
    save(art(s, pad=0.1), f'{ROOT}/www/icons/maskable-{s}.png')
save(art(180), f'{ROOT}/www/icons/apple-touch-icon.png')
save(art(64), f'{ROOT}/www/icons/favicon.png')
# Android launcher icons: legacy (square) + adaptive foreground (108dp canvas, art in the 66dp safe zone)
dens = {'mdpi': 1, 'hdpi': 1.5, 'xhdpi': 2, 'xxhdpi': 3, 'xxxhdpi': 4}
for k, m in dens.items():
    save(art(int(48 * m)), f'{ROOT}/android-res/mipmap-{k}/ic_launcher.png')
    save(art(int(48 * m)), f'{ROOT}/android-res/mipmap-{k}/ic_launcher_round.png')
    fg = int(108 * m)
    canvas = Image.new('RGBA', (fg, fg), RED)
    inner = art(int(72 * m))
    canvas.alpha_composite(inner, ((fg - inner.width) // 2, (fg - inner.height) // 2))
    save(canvas, f'{ROOT}/android-res/mipmap-{k}/ic_launcher_foreground.png')
print('icons done')
