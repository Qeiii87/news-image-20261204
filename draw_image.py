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
    """Drawn illustration: Kyiv skyline, the Oasis mall, smoke and fire."""
    # Dusk sky bands.
    bands = 14
    for i in range(bands):
        t = i / (bands - 1)
        r = int(SKY_TOP[0] + (SKY[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY[2] - SKY_TOP[2]) * t)
        y0 = y + int(h * i / bands)
        y1 = y + int(h * (i + 1) / bands)
        draw.rectangle([x, y0, x + w, y1], fill=(r, g, b))
    # Low sun.
    cx, cy = x + int(w * 0.78), y + int(h * 0.30)
    draw.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(235, 120, 40))
    draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(245, 178, 60))
    # Far skyline silhouettes.
    base = y + h
    towers = [
        (0.02, 0.52, 0.10, 0.16),
        (0.13, 0.44, 0.07, 0.24),
        (0.21, 0.58, 0.09, 0.10),
        (0.31, 0.47, 0.06, 0.21),
        (0.62, 0.50, 0.08, 0.18),
        (0.71, 0.42, 0.07, 0.26),
        (0.86, 0.55, 0.10, 0.13),
    ]
    for fx, fy, fw, fh in towers:
        tx = x + int(w * fx)
        tw = int(w * fw)
        th = int(h * fh)
        ty = base - int(h * 0.62) - th + int(h * 0.10)
        draw.rectangle([tx, ty, tx + tw, base - int(h * 0.30)], fill=(96, 84, 96))
        for wy in range(ty + 10, base - int(h * 0.30) - 8, 16):
            for wx in range(tx + 5, tx + tw - 5, 12):
                draw.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 214, 120))
    # Ground.
    draw.rectangle([x, base - int(h * 0.30), x + w, base], fill=(58, 54, 60))
    # The mall: low wide building, centre-left.
    mx = x + int(w * 0.08)
    my = base - int(h * 0.56)
    mw = int(w * 0.52)
    mh = int(h * 0.42)
    draw.rectangle([mx, my, mx + mw, my + mh], fill=(226, 220, 205))
    draw.rectangle([mx, my, mx + mw, my + 14], fill=(178, 34, 28))
    draw.text((mx + 16, my + 22), "OASIS", font=font(SANS_B, 26),
              fill=(28, 64, 110))
    for i in range(6):
        wx = mx + 18 + i * 52
        draw.rectangle([wx, my + 54, wx + 38, my + mh - 10],
                       fill=(120, 140, 165))
    # Blast glow and smoke above the mall roof.
    bx, by = mx + int(mw * 0.62), my - 6
    for r, col in ((46, (255, 140, 40)), (34, (255, 180, 60)),
                   (22, (255, 220, 110)), (12, (255, 246, 200))):
        draw.ellipse([bx - r, by - r, bx + r, by + r], fill=col)
    smoke = [
        (0.42, 0.28, 30, (120, 116, 110)),
        (0.50, 0.20, 36, (105, 101, 96)),
        (0.60, 0.28, 28, (120, 116, 110)),
        (0.55, 0.16, 24, (140, 136, 130)),
        (0.68, 0.24, 22, (150, 146, 140)),
    ]
    for fx, fy, r, col in smoke:
        sx = x + int(w * fx)
        sy = y + int(h * fy)
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=col)
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=3)


def panel(draw, x, y, w, h, kicker_text, head, sub):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    tx = x + 14
    ty = y + 12
    ty = kicker(draw, tx, ty, kicker_text)
    ty = headline(draw, tx, ty, head, 24, w - 28)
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
    y = headline(d, lx, y, "KYIV MALL HIT AS RUSSIA\nBOMBS CAPITAL FOR\nTHIRD DAY", 40, lw)
    y = body(d, lx, y + 6,
             "A Russian strike on the Oasis shopping centre in "
             "Obolon kills four and injures 26 — five die in Kyiv "
             "as the bombing enters a third day.",
             20, lw)
    scene_y = y + 10
    scene_h = 190
    draw_lead_scene(d, lx, scene_y, lw, scene_h)
    y = scene_y + scene_h + 12
    y = body(d, lx, y,
             "Zelenskyy: the drone struck \u201can ordinary "
             "shopping centre\u201d.",
             19, lw)

    # Right column: two stories.
    rx, rw = 668, W - MARGIN - 668
    y = 196
    y = kicker(d, rx, y, "UKRAINE FIGHTS BACK")
    y = headline(d, rx, y, "KYIV SENDS 900 DRONES AT RUSSIA", 27, rw)
    y = body(d, rx, y + 4,
             "Ukraine launches hundreds of drones overnight at more "
             "than 20 Russian regions. Moscow says it shot down 918 "
             "and hit two cargo ships off Odesa.",
             19, rw)
    rule(d, rx, y + 8, rx + rw, 1, LIGHTGREY)
    y += 22
    y = kicker(d, rx, y, "CLIMATE  ·  UNITED NATIONS")
    y = headline(d, rx, y, "STRONGEST EL NI\u00d1O ON RECORD TO PEAK", 27, rw)
    y = body(d, rx, y + 4,
             "The UN weather agency warns the record El Ni\u00f1o "
             "will peak in December and January. November was the "
             "first month ever more than 2\u00b0C above "
             "pre-industrial levels.",
             19, rw)

    # Middle band: three panels.
    my = 696
    mh = 140
    pw = (W - 2 * MARGIN - 2 * 14) // 3
    panel(d, MARGIN, my, pw, mh, "TECH  ·  WASHINGTON",
          "NVIDIA CHIEF GRILLED",
          "Huang faces senators over Nvidia chips reaching China.")
    panel(d, MARGIN + pw + 14, my, pw, mh, "ASIA  ·  BEIJING",
          "KIM ENDS STATE VISIT TO CHINA",
          "Kim wraps up his visit after talks with President Xi.")
    panel(d, MARGIN + 2 * (pw + 14), my, pw, mh, "JUSTICE  ·  THE HAGUE",
          "RESSA ENDS ICC TESTIMONY",
          "Maria Ressa finishes her evidence in the Duterte trial.")

    # Bottom band: three panels.
    by = 850
    bh = 138
    panel(d, MARGIN, by, pw, bh, "EUROPE  ·  ESTONIA",
          "ESTONIA SHUTS ITS BORDER",
          "Tallinn closes the border over sabotage plots.")
    panel(d, MARGIN + pw + 14, by, pw, bh, "AID  ·  AFRICA",
          "UN SEEKS $2.8BN FOR HUNGER",
          "The UN appeals for funds as famine threatens the Horn.")
    panel(d, MARGIN + 2 * (pw + 14), by, pw, bh, "SPORT",
          "NEWCASTLE BEAT MAN UTD 2\u20131",
          "Barnes scores twice; Gukesh draws game 7.")

    # Footer.
    rule(d, MARGIN, 996, W - MARGIN, 2)
    foot = "FRIDAY 4 DECEMBER 2026  ·  One day, one image."
    ff = font(SANS_B, 16)
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 1002 - 2), foot, font=ff, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
