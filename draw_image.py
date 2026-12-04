#!/usr/bin/env python3
"""Draw the front page for Friday 4 December 2026.

Pure stdlib + Pillow. Deterministic: same input always yields the same
bytes (no timestamps, no randomness, fixed drawing order).
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 30

PAPER = (247, 243, 234)
INK = (24, 24, 22)
RED = (178, 34, 28)
DARKRED = (140, 22, 18)
BLUE = (28, 64, 110)
GREY = (92, 90, 84)
LIGHTGREY = (214, 209, 196)
SKY = (250, 214, 158)
SKY_TOP = (254, 238, 205)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, fill=INK, spacing=4):
    """Draw wrapped text; return y just below the block."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, x, y, label, color=RED):
    fnt = font(SANS_B, 19)
    draw.text((x, y), label, font=fnt, fill=color)
    return y + 26


def headline(draw, x, y, text, size, max_w, fill=INK):
    fnt = font(SERIF_B, size)
    return text_block(draw, x, y, text, fnt, max_w, fill=fill, spacing=2)


def body(draw, x, y, text, size, max_w, fill=INK):
    fnt = font(SANS, size)
    return text_block(draw, x, y, text, fnt, max_w, fill=fill, spacing=3)


def draw_lead_scene(draw, x, y, w, h):
    """Drawn illustration: Kyiv at dawn on its day of mourning.

    A pale dawn sky over the city skyline and a domed church, the
    Ukrainian flag at half-mast, and a row of candles in the
    foreground.
    """
    # Dawn sky bands: soft blue-grey high, pale gold low.
    bands = 14
    top = (168, 188, 208)
    bot = (248, 220, 170)
    for i in range(bands):
        t = i / (bands - 1)
        r = int(top[0] + (bot[0] - top[0]) * t)
        g = int(top[1] + (bot[1] - top[1]) * t)
        b = int(top[2] + (bot[2] - top[2]) * t)
        y0 = y + int(h * i / bands)
        y1 = y + int(h * (i + 1) / bands)
        draw.rectangle([x, y0, x + w, y1], fill=(r, g, b))
    # Low pale sun.
    cx, cy = x + int(w * 0.80), y + int(h * 0.28)
    draw.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(240, 200, 120))
    draw.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(250, 224, 160))
    # Far skyline silhouettes.
    base = y + h
    ground = base - int(h * 0.28)
    towers = [
        (0.02, 0.10, 0.16),
        (0.13, 0.07, 0.24),
        (0.21, 0.09, 0.10),
        (0.30, 0.06, 0.20),
        (0.62, 0.08, 0.18),
        (0.72, 0.07, 0.26),
        (0.86, 0.10, 0.13),
    ]
    for fx, fw, fh in towers:
        tx = x + int(w * fx)
        tw = int(w * fw)
        th = int(h * fh)
        ty = ground - th
        draw.rectangle([tx, ty, tx + tw, ground], fill=(88, 92, 108))
        for wy in range(ty + 8, ground - 6, 14):
            for wx in range(tx + 4, tx + tw - 4, 11):
                draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(255, 214, 120))
    # Domed church, centre.
    cx0 = x + int(w * 0.45)
    cw = int(w * 0.13)
    ch = int(h * 0.30)
    draw.rectangle([cx0, ground - ch, cx0 + cw, ground], fill=(110, 104, 118))
    draw.ellipse([cx0 + int(cw * 0.18), ground - ch - int(h * 0.16),
                  cx0 + int(cw * 0.82), ground - ch + 6],
                 fill=(72, 96, 140))
    draw.rectangle([cx0 + int(cw / 2) - 2, ground - ch - int(h * 0.22),
                    cx0 + int(cw / 2) + 2, ground - ch - int(h * 0.14)],
                   fill=(200, 180, 90))
    # Flagpole with the Ukrainian flag at half-mast.
    fx0 = x + int(w * 0.06)
    draw.rectangle([fx0, ground - int(h * 0.52), fx0 + 4, ground],
                   fill=(60, 58, 64))
    fw, fh = 64, 34
    fy = ground - int(h * 0.44)
    draw.rectangle([fx0 + 4, fy, fx0 + 4 + fw, fy + fh // 2],
                   fill=(0, 91, 187))
    draw.rectangle([fx0 + 4, fy + fh // 2, fx0 + 4 + fw, fy + fh],
                   fill=(255, 213, 0))
    # Ground.
    draw.rectangle([x, ground, x + w, base], fill=(52, 50, 56))
    # Row of candles.
    n = 9
    for i in range(n):
        ccx = x + int(w * (0.08 + 0.84 * i / (n - 1)))
        chh = 16 + (i % 3) * 6
        cty = base - 14 - chh
        draw.rectangle([ccx - 5, cty, ccx + 5, base - 14],
                       fill=(238, 232, 214))
        draw.ellipse([ccx - 4, cty - 12, ccx + 4, cty - 2],
                     fill=(255, 190, 60))
        draw.ellipse([ccx - 2, cty - 9, ccx + 2, cty - 4],
                     fill=(255, 240, 180))
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=3)


def panel(draw, x, y, w, h, kicker_text, head, sub):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    tx = x + 14
    ty = y + 12
    ty = kicker(draw, tx, ty, kicker_text)
    ty = headline(draw, tx, ty, head, 22, w - 28)
    body(draw, tx, ty + 2, sub, 17, w - 28)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 62)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 18), title, font=tf, fill=INK)
    rule(d, MARGIN, 96, W - MARGIN, 4)
    date = "FRIDAY  4  DECEMBER  2026"
    df = font(SANS_B, 30)
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 106), date, font=df, fill=RED)
    rule(d, MARGIN, 148, W - MARGIN, 2)
    tag = "The day's world news in one image  ·  Kyiv  ·  Washington  ·  Beijing  ·  The Hague"
    sf = font(SANS, 18)
    sw = d.textlength(tag, font=sf)
    d.text(((W - sw) / 2, 156), tag, font=sf, fill=GREY)

    # Lead story, left column.
    lx, lw = MARGIN, 612
    y = 196
    y = kicker(d, lx, y, "LEAD  ·  UKRAINE")
    y = headline(d, lx, y, "KYIV FALLS SILENT\nTO MOURN ITS DEAD", 40, lw)
    y = body(d, lx, y + 6,
             "Kyiv observes a day of mourning on Friday for the 13 "
             "people killed in Russian strikes on 2 and 3 December, "
             "four of them at a shopping centre in Obolon. Flags fly "
             "at half-mast and entertainment is banned, as President "
             "Volodymyr Zelenskyy renews his plea for air-defence "
             "interceptors.",
             20, lw)
    scene_y = y + 10
    scene_h = 190
    draw_lead_scene(d, lx, scene_y, lw, scene_h)
    y = scene_y + scene_h + 12
    y = body(d, lx, y,
             "Candles burn in Kyiv for the 13 killed in the strikes "
             "on 2 and 3 December.",
             19, lw)

    # Right column: two stories.
    rx, rw = 668, W - MARGIN - 668
    y = 196
    y = kicker(d, rx, y, "ASIA  ·  PYONGYANG")
    y = headline(d, rx, y, "KIM RETURNS HOME AFTER CHINA VISIT", 27, rw)
    y = body(d, rx, y + 4,
             "Kim crossed back into North Korea at dawn on Friday "
             "aboard his private train, ending his first state visit "
             "to China after talks with President Xi Jinping in "
             "Beijing.",
             19, rw)
    rule(d, rx, y + 8, rx + rw, 1, LIGHTGREY)
    y += 22
    y = kicker(d, rx, y, "EUROPE  ·  ITALY")
    y = headline(d, rx, y, "ITALY STANDS STILL AS UNIONS STRIKE", 27, rw)
    y = body(d, rx, y + 4,
             "Grassroots unions stage a nationwide general strike, "
             "halting high-speed rail, flights, transport, schools "
             "and clinics. Marches are planned in 11 cities.",
             19, rw)

    # Middle band: three panels.
    my = 696
    mh = 140
    pw = (W - 2 * MARGIN - 2 * 14) // 3
    panel(d, MARGIN, my, pw, mh, "MIDDLE EAST  ·  HORMUZ",
          "HORMUZ MINE CLAIMS",
          "Tehran says more tankers hit mines; none named.")
    panel(d, MARGIN + pw + 14, my, pw, mh, "JUSTICE  ·  WASHINGTON",
          "BOLTON FACES SENTENCING",
          "Prosecutors seek five years after his June guilty plea.")
    panel(d, MARGIN + 2 * (pw + 14), my, pw, mh, "EUROPE  ·  PARIS",
          "SHADOW FLEET TALKS",
          "Paris hosts 40 nations; the EU lists about 670 ships.")

    # Bottom band: three panels.
    by = 850
    bh = 138
    panel(d, MARGIN, by, pw, bh, "ECONOMY  ·  WASHINGTON",
          "JOBS TEST FOR THE FED",
          "US payrolls are forecast to rise about 90,000; jobless 4.1%.")
    panel(d, MARGIN + pw + 14, by, pw, bh, "ASIA  ·  NEW DELHI",
          "INDIA HAILS WOMEN'S QUOTA",
          "Modi hails bills reserving a third of seats for women.")
    panel(d, MARGIN + 2 * (pw + 14), by, pw, bh, "JUSTICE  ·  THE HAGUE",
          "DUTERTE TRIAL RESUMES",
          "The Hague court resumes on Friday with a second witness.")

    # Footer.
    rule(d, MARGIN, 996, W - MARGIN, 2)
    foot = "FRIDAY 4 DECEMBER 2026  ·  One day, one image."
    ff = font(SANS_B, 16)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 1002 - 2), foot, font=ff, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
