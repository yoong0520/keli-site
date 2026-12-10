#!/usr/bin/env python3
"""KELI 앱 아이콘(PWA) 생성: 기존 apple-touch-icon(파란 바탕 흰 K + 주황 점)을 도형으로 다시 그려 선명한 큰 크기로 만든다.
python3 gen/app_icons.py → assets/img/app/icon-{192,512}.png, maskable-512.png, apple-touch-icon.png(180) (2026-12-11)"""
import os
from PIL import Image, ImageDraw
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BLUE, ORANGE, WHITE = (0, 91, 172), (238, 150, 42), (255, 255, 255)
# 180 단위 좌표(원래 아이콘에서 잰 값)
_K512 = [(147, 102), (218, 102), (218, 218), (303, 102), (366, 102), (292, 220), (398, 399), (320, 399), (250, 278), (218, 320), (218, 399), (147, 399)]
K = [(x * 180 / 512, y * 180 / 512) for x, y in _K512]   # 원래 아이콘의 K 윤곽(512 크기에서 잰 값)
DOT = (409 * 180 / 512, 112 * 180 / 512, 44 * 180 / 512)

def draw(size, scale=1.0):
    S = 4; n = size * S
    im = Image.new('RGB', (n, n), BLUE); d = ImageDraw.Draw(im)
    k = n / 180 * scale; off = n * (1 - scale) / 2 + n * 0.0
    cx = (147 + 453) / 2 * 180 / 512  # 글자 묶음(K+점)의 가운데, 줄일 때 가운데로 모은다
    cy = (68 + 399) / 2 * 180 / 512
    def P(x, y):
        return ((x - cx) * k + n / 2, (y - cy) * k + n / 2) if scale != 1.0 else (x * n / 180, y * n / 180)
    d.polygon([P(*p) for p in K], fill=WHITE)
    x, y, r = DOT; (px, py) = P(x, y); rr = r * (k if scale != 1.0 else n / 180)
    d.ellipse([px - rr, py - rr, px + rr, py + rr], fill=ORANGE)
    return im.resize((size, size), Image.LANCZOS)

if __name__ == '__main__':
    out = os.path.join(ROOT, 'assets', 'img', 'app'); os.makedirs(out, exist_ok=True)
    for s in (192, 512):
        draw(s).save(os.path.join(out, f'icon-{s}.png'), optimize=True)
    draw(512, scale=0.72).save(os.path.join(out, 'maskable-512.png'), optimize=True)   # 안전 영역(가운데 80%) 안에 들어가게
    draw(180).save(os.path.join(out, 'apple-touch-icon.png'), optimize=True)
    print('ok')
