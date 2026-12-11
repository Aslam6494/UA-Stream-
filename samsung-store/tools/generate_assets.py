#!/usr/bin/env python3
"""Generate UA Stream Samsung TV Store assets (original branding only).

Requires Pillow. Usage: python3 generate_assets.py [output_dir]
No third-party channel logos are used; channel names appear as plain text
in representative UI screenshots, matching the app's own channel list.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..")
ASSETS = os.path.join(OUT, "assets")
SHOTS = os.path.join(OUT, "screenshots")
os.makedirs(ASSETS, exist_ok=True)
os.makedirs(SHOTS, exist_ok=True)

OBSIDIAN = (9, 11, 15)
PANEL = (18, 22, 31)
PANEL2 = (27, 33, 46)
CRIMSON = (225, 29, 72)
ROSE = (244, 63, 94)
WHITE = (244, 246, 250)
MUTED = (148, 163, 184)
GREEN = (34, 197, 94)

FONT_CANDIDATES_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]


def font(size, bold=False):
    for path in FONT_CANDIDATES_BOLD if bold else FONT_CANDIDATES:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def gradient(w, h, top=OBSIDIAN, bottom=(38, 10, 20)):
    img = Image.new("RGB", (w, h), top)
    px = img.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        row = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        for x in range(w):
            px[x, y] = row
    return img


def glow(img, cx, cy, r, color=CRIMSON, alpha=90):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color + (alpha,))
    layer = layer.filter(ImageFilter.GaussianBlur(r // 2))
    img.alpha_composite(layer)


def monogram(d, x, y, s):
    """UA monogram matching src/components/UaStreamLogo.tsx (64x64 viewBox)."""
    def p(px, py):
        return (x + px / 64 * s, y + py / 64 * s)
    d.rounded_rectangle([p(1.5, 1.5), p(62.5, 62.5)], radius=s * 0.22,
                        fill=(9, 11, 15, 255), outline=(255, 255, 255, 60), width=max(2, int(s * 0.03)))
    d.polygon([p(42, 8), p(55, 8), p(60, 13), p(60, 24)], fill=CRIMSON + (70,))
    # U
    u = [p(14, 18), p(14, 36.5), p(18, 46), p(27, 50), p(36, 46), p(40, 36.5),
         p(40, 18), p(33, 18), p(33, 36), p(31, 41), p(27, 43.4), p(23, 41),
         p(21, 36), p(21, 18)]
    d.polygon(u, fill=WHITE + (255,))
    # A slash
    d.polygon([p(38.8, 50), p(49.8, 18), p(42.5, 18), p(31.5, 50)], fill=CRIMSON + (255,))
    d.rectangle([p(44.5, 38.5), p(54.5, 44.5)], fill=ROSE + (255,))


def wordmark(d, x, y, size, tagline=None, center_w=None):
    f = font(size, bold=True)
    ua, rest = "UA ", "Stream"
    w_ua = d.textlength(ua, font=f)
    w_rest = d.textlength(rest, font=f)
    total = w_ua + w_rest
    if center_w:
        x = (center_w - total) / 2
    d.text((x, y), ua, font=f, fill=WHITE + (255,))
    d.text((x + w_ua, y), rest, font=f, fill=ROSE + (255,))
    if tagline:
        tf = font(int(size * 0.34))
        tw = d.textlength(tagline, font=tf)
        tx = (center_w - tw) / 2 if center_w else x + 4
        d.text((tx, y + size * 1.18), tagline, font=tf, fill=MUTED + (255,))
    return total


def play_triangle(d, cx, cy, r, color=WHITE):
    d.polygon([(cx - r * 0.55, cy - r), (cx - r * 0.55, cy + r), (cx + r, cy)],
              fill=color + (255,))


def save(img, path, max_kb=None):
    img.save(path, optimize=True)
    if max_kb and os.path.getsize(path) > max_kb * 1024:
        # Re-save with palette quantisation to meet Samsung size limits.
        q = img.convert("RGBA").quantize(colors=128, method=Image.Quantize.FASTOCTREE)
        q.save(path, optimize=True)
    print(path, img.size, os.path.getsize(path) // 1024, "KB")


# ---------------------------------------------------------------- icon/logo/bg
def make_icon():
    w, h = 512, 423
    img = gradient(w, h).convert("RGBA")
    glow(img, w * 0.82, h * 0.1, 190)
    d = ImageDraw.Draw(img)
    monogram(d, (w - 190) / 2, 52, 190)
    wordmark(d, 0, 262, 64, center_w=w)
    tf = font(30)
    t = "LIVE TV"
    d.text(((w - d.textlength(t, font=tf)) / 2, 348), t, font=tf, fill=MUTED + (255,))
    save(img, os.path.join(ASSETS, "icon-512x423.png"), max_kb=300)


def make_logo():
    w, h = 1920, 1080
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    monogram(d, w / 2 - 470, h / 2 - 190, 380)
    wordmark(d, w / 2 - 40, h / 2 - 130, 170)
    tf = font(62)
    d.text((w / 2 - 34, h / 2 + 78), "Live TV", font=tf, fill=MUTED + (255,))
    save(img, os.path.join(ASSETS, "logo-1920x1080.png"), max_kb=300)


def make_background():
    w, h = 1920, 1080
    img = gradient(w, h).convert("RGBA")
    glow(img, w * 0.88, h * 0.05, 520)
    glow(img, w * 0.05, h * 1.0, 420, alpha=55)
    d = ImageDraw.Draw(img)
    for i in range(6):  # subtle diagonal studio lines
        x = w * 0.55 + i * 150
        d.line([(x, h), (x + 520, 0)], fill=(255, 255, 255, 14), width=3)
    monogram(d, 150, 330, 300)
    wordmark(d, 510, 400, 150)
    tf = font(58)
    d.text((518, 590), "Bangladesh live TV, sports and more", font=tf, fill=MUTED + (255,))
    d.rounded_rectangle([518, 690, 518 + 330, 762], radius=36, fill=CRIMSON + (255,))
    bf = font(40, bold=True)
    t = "WATCH LIVE"
    d.text((518 + (330 - d.textlength(t, font=bf)) / 2, 704), t, font=bf, fill=WHITE + (255,))
    save(img.convert("RGB"), os.path.join(ASSETS, "background-1920x1080.jpg"))


# ---------------------------------------------------------------- screenshots
CHANNELS = [
    ("CH001", "Ananda TV", "Bangladesh"),
    ("CH002", "Boishakhi TV", "Bangladesh"),
    ("CH003", "Channel S", "Bangladesh"),
    ("CH004", "Gazi TV", "Bangladesh"),
    ("CH005", "Madani Channel Bangla", "Bangladesh"),
    ("CH006", "Matribhumi TV", "Bangladesh"),
    ("CH007", "My TV", "Bangladesh"),
    ("CH008", "NAN TV", "Bangladesh"),
    ("CH009", "Rajdhani TV", "Bangladesh"),
    ("CH010", "RTV", "Bangladesh"),
]
TABS = ["All", "Bangladesh", "Indian Bangla", "Sports", "Entertainment", "Global"]


def base_screen():
    w, h = 1920, 1080
    img = gradient(w, h, bottom=(24, 8, 16)).convert("RGBA")
    glow(img, w * 0.9, 0, 460, alpha=70)
    return img, ImageDraw.Draw(img)


def header(d, title=None):
    monogram(d, 64, 48, 84)
    wordmark(d, 172, 62, 58)
    if title:
        f = font(44, bold=True)
        d.text((1920 - 64 - d.textlength(title, font=f), 68), title, font=f, fill=MUTED + (255,))


def footer_hints(d, text):
    f = font(34)
    d.text((64, 1000), text, font=f, fill=MUTED + (255,))


def shot_player():
    img, d = base_screen()
    # Video area: abstract broadcast scene, no third-party imagery/logos.
    d.rounded_rectangle([64, 176, 1856, 880], radius=28, fill=(13, 18, 30, 255),
                        outline=(255, 255, 255, 40), width=2)
    glow(img, 960, 500, 430, alpha=80)
    d = ImageDraw.Draw(img)
    for i, r in enumerate((300, 220, 145)):
        d.ellipse([960 - r, 528 - r, 960 + r, 528 + r],
                  outline=CRIMSON + (90 - i * 20,), width=5)
    d.ellipse([960 - 92, 528 - 92, 960 + 92, 528 + 92], fill=CRIMSON + (255,))
    play_triangle(d, 968, 528, 46)
    header(d)
    # LIVE badge + channel info bar (matches LivePlayer overlay)
    d.rounded_rectangle([108, 216, 268, 276], radius=14, fill=CRIMSON + (255,))
    f = font(38, bold=True)
    d.text((136, 226), "LIVE", font=f, fill=WHITE + (255,))
    d.rounded_rectangle([64, 880, 1856, 972], radius=0, fill=(0, 0, 0, 0))
    d.text((64, 896), "CH001  Ananda TV", font=font(52, bold=True), fill=WHITE + (255,))
    d.text((64, 956), "Bangladesh  ·  Bengali", font=font(36), fill=MUTED + (255,))
    hints = "◀ Channels    ▲▼ Zap    ENTER Info    BACK Exit"
    hf = font(36)
    d.text((1856 - d.textlength(hints, font=hf), 922), hints, font=hf, fill=MUTED + (255,))
    save(img.convert("RGB"), os.path.join(SHOTS, "screenshot-1-live-player.png"))


def channel_rows(d, x, y, w, rows, focused=0, row_h=92):
    for i, (num, name, group) in enumerate(rows):
        top = y + i * (row_h + 14)
        if top + row_h > 980:
            break
        fill = PANEL2 + (255,) if i == focused else PANEL + (235,)
        d.rounded_rectangle([x, top, x + w, top + row_h], radius=18, fill=fill,
                            outline=CRIMSON + (255,) if i == focused else (255, 255, 255, 26),
                            width=4 if i == focused else 2)
        d.text((x + 32, top + 24), num, font=font(36, bold=True), fill=ROSE + (255,))
        d.text((x + 220, top + 20), name, font=font(42, bold=True), fill=WHITE + (255,))
        gf = font(34)
        d.text((x + w - 32 - d.textlength(group, font=gf), top + 28), group,
               font=gf, fill=MUTED + (255,))


def tabs(d, x, y, active):
    cx = x
    for t in TABS:
        f = font(36, bold=(t == active))
        tw = d.textlength(t, font=f) + 56
        d.rounded_rectangle([cx, y, cx + tw, y + 72], radius=36,
                            fill=CRIMSON + (255,) if t == active else PANEL + (235,),
                            outline=(255, 255, 255, 30), width=2)
        d.text((cx + 28, y + 14), t, font=f, fill=WHITE + (255,))
        cx += tw + 20


def shot_channels():
    img, d = base_screen()
    header(d, "Channels")
    tabs(d, 64, 176, "Bangladesh")
    channel_rows(d, 64, 292, 1792, CHANNELS[:6], focused=0)
    footer_hints(d, "▲▼ Move    ENTER Watch    BACK Close")
    save(img.convert("RGB"), os.path.join(SHOTS, "screenshot-2-channel-list.png"))


def shot_sports():
    img, d = base_screen()
    header(d, "Sports")
    tabs(d, 64, 176, "Sports")
    matches = [
        ("LIVE", "Live Match", "Cricket  ·  Watch now"),
        ("UPCOMING", "Upcoming Match", "Cricket  ·  Fixture listed in app"),
        ("LIVE", "Live Sports Feed", "Football  ·  Watch now"),
        ("UPCOMING", "Match Centre", "Fixtures update automatically"),
    ]
    y = 292
    for i, (badge, title, sub) in enumerate(matches):
        d.rounded_rectangle([64, y, 1856, y + 148], radius=20,
                            fill=PANEL2 + (255,) if i == 0 else PANEL + (235,),
                            outline=CRIMSON + (255,) if i == 0 else (255, 255, 255, 26),
                            width=4 if i == 0 else 2)
        col = CRIMSON if badge == "LIVE" else (71, 85, 105)
        d.rounded_rectangle([100, y + 44, 100 + 240, y + 104], radius=14, fill=col + (255,))
        bf = font(34, bold=True)
        d.text((100 + (240 - d.textlength(badge, font=bf)) / 2, y + 56), badge,
               font=bf, fill=WHITE + (255,))
        d.text((400, y + 28), title, font=font(48, bold=True), fill=WHITE + (255,))
        d.text((400, y + 90), sub, font=font(36), fill=MUTED + (255,))
        play_triangle(d, 1760, y + 74, 34, color=ROSE)
        y += 172
    footer_hints(d, "▲▼ Move    ENTER Watch    BACK Close")
    save(img.convert("RGB"), os.path.join(SHOTS, "screenshot-3-sports.png"))


def shot_search():
    img, d = base_screen()
    header(d, "Search")
    # Search box (matches ChannelDrawer placeholder)
    d.rounded_rectangle([64, 176, 1856, 276], radius=20, fill=PANEL + (255,),
                        outline=CRIMSON + (255,), width=4)
    d.text((112, 202), "Ananda", font=font(48, bold=True), fill=WHITE + (255,))
    d.rectangle([112 + d.textlength("Ananda", font=font(48, bold=True)) + 12, 204,
                 112 + d.textlength("Ananda", font=font(48, bold=True)) + 18, 252],
                fill=ROSE + (255,))
    sf = font(36)
    d.text((1856 - 48 - d.textlength("Search channels", font=sf), 208),
           "Search channels", font=sf, fill=MUTED + (255,))
    channel_rows(d, 64, 330, 1792, [CHANNELS[0]], focused=0)
    # Remote hint card
    d.rounded_rectangle([64, 560, 1856, 920], radius=24, fill=PANEL + (220,),
                        outline=(255, 255, 255, 30), width=2)
    d.text((112, 600), "Made for your TV remote", font=font(52, bold=True), fill=WHITE + (255,))
    lines = [
        "D-pad  —  move through channels and menus",
        "OK / ENTER  —  watch the selected channel",
        "Channel ▲▼  —  zap to the next or previous channel",
        "Number keys  —  dial a channel directly (Direct Dial)",
        "BACK  —  close the list, then exit the app",
    ]
    y = 684
    for line in lines:
        d.text((112, y), "•  " + line, font=font(40), fill=MUTED + (255,))
        y += 52
    footer_hints(d, "Type to search    ENTER Watch    BACK Close")
    save(img.convert("RGB"), os.path.join(SHOTS, "screenshot-4-search-remote.png"))


if __name__ == "__main__":
    make_icon()
    make_logo()
    make_background()
    shot_player()
    shot_channels()
    shot_sports()
    shot_search()
