"""Social preview, README banner and profile card for Star-O-Matic, in the style of
Kerf-O-Matic's: warm near-black field, letter-spaced eyebrow, large sans title,
subtitle, pills, URL – and on the right an abstract drawing of the product that
fades in from the left: a window star as fine gold lines with glowing cut-outs and
a 25-point advent star as a 3D line drawing."""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

OUT = sys.argv[1]
FONT = '/System/Library/Fonts/HelveticaNeue.ttc'
BG = (10, 14, 32)                          # deep night blue
GOLD = (226, 168, 75)
CREAM = (244, 239, 230)
SUB = (216, 208, 196)
MUTED = (136, 140, 168)
GLOW = (255, 214, 140)
S = 2                                     # supersampling


def font(size, idx):
    return ImageFont.truetype(FONT, size * S, index=idx)


def spaced(d, xy, text, f, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + track * S
    return x


def sparkle(cx, cy, r, n=24):
    """four-point star with concave sides, as a polygon"""
    pts = []
    for i in range(4 * n):
        t = i / (4 * n) * 2 * math.pi
        # astroid-like: |x|^(2/3) + |y|^(2/3) = r^(2/3), slightly fuller
        c, s = math.cos(t), math.sin(t)
        x = r * math.copysign(abs(c) ** 2.6, c)
        y = r * math.copysign(abs(s) ** 2.6, s)
        pts.append((cx + x, cy + y))
    return pts


def dist_line(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    return abs((px - ax) * (by - ay) - (py - ay) * (bx - ax)) / math.hypot(bx - ax, by - ay)


def in_tri(p, a, b, c):
    def s(p1, p2, p3):
        return (p1[0] - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (p1[1] - p3[1])
    d1, d2, d3 = s(p, a, b), s(p, b, c), s(p, c, a)
    return not ((d1 < 0 or d2 < 0 or d3 < 0) and (d1 > 0 or d2 > 0 or d3 > 0))


def scatter(tri, rnd, count, size, margin, apex_clear):
    a, b, c = tri
    out = []
    for _ in range(count * 60):
        if len(out) >= count:
            break
        u, v = rnd.random(), rnd.random()
        if u + v > 1:
            u, v = 1 - u, 1 - v
        p = (a[0] + u * (b[0] - a[0]) + v * (c[0] - a[0]), a[1] + u * (b[1] - a[1]) + v * (c[1] - a[1]))
        big = rnd.random() < 0.4
        r = size * (0.55 + 0.45 * rnd.random() if big else 0.2 + 0.12 * rnd.random())
        cl = r + margin
        if math.hypot(p[0] - a[0], p[1] - a[1]) < apex_clear:
            continue
        if min(dist_line(p, a, b), dist_line(p, a, c), dist_line(p, b, c)) < cl:
            continue
        if any(math.hypot(p[0] - q[0], p[1] - q[1]) < q[2] + r + margin for q in out):
            continue
        out.append((p[0], p[1], r, big))
    return out


def window_star(lines, glow, cx, cy, R, n=8, inner=0.32, seed=3):
    """front view of a window star: outline, folds, glowing cut-outs"""
    dl, dg = ImageDraw.Draw(lines), ImageDraw.Draw(glow)
    V = []
    for k in range(2 * n):
        th = -math.pi / 2 + k * math.pi / n
        rad = R if k % 2 == 0 else R * inner
        V.append((cx + rad * math.cos(th), cy + rad * math.sin(th)))
    C = (cx, cy)
    w = max(1, int(1.6 * S))
    dl.polygon(V, fill=(0, 0, 0, 0))                    # in front: erases what lies behind
    dg.polygon(V, fill=(0, 0, 0, 0))
    for k in range(2 * n):                               # folds: to tips bright, to inner corners dim
        a = 150 if k % 2 == 0 else 70
        dl.line([C, V[k]], fill=GOLD + (a,), width=w)
    dl.line(V + [V[0]], fill=GOLD + (190,), width=w, joint='curve')
    rnd = random.Random(seed)
    for k in range(2 * n):
        tri = (C, V[k], V[(k + 1) % (2 * n)])
        for x, y, r, big in scatter(tri, rnd, 16, R * 0.03, R * 0.012, R * 0.16):
            if big:
                dg.polygon(sparkle(x, y, r * 1.15), fill=GLOW + (255,))
            else:
                dg.ellipse([x - r, y - r, x + r, y + r], fill=GLOW + (255,))


def advent_star(lines, glow, cx, cy, size, rot=(0.42, -0.3), seed=5):
    """the 25-point advent star as a 3D line drawing (front faces only)"""
    Q = 1 + math.sqrt(2)
    faces = []
    def add(pts):
        c = [sum(p[i] for p in pts) / len(pts) for i in range(3)]
        l = math.sqrt(sum(v * v for v in c)); nrm = [v / l for v in c]
        u = [pts[0][i] - c[i] for i in range(3)]; lu = math.sqrt(sum(v * v for v in u)); u = [v / lu for v in u]
        w = [nrm[1] * u[2] - nrm[2] * u[1], nrm[2] * u[0] - nrm[0] * u[2], nrm[0] * u[1] - nrm[1] * u[0]]
        pts.sort(key=lambda p: math.atan2(sum((p[i] - c[i]) * w[i] for i in range(3)), sum((p[i] - c[i]) * u[i] for i in range(3))))
        faces.append((pts, nrm))
    for k in range(3):
        for s in (1, -1):
            pts = []
            for a in (1, -1):
                for b in (1, -1):
                    p = [0, 0, 0]; p[k] = s * Q; p[(k + 1) % 3] = a; p[(k + 2) % 3] = b; pts.append(p)
            add(pts)
    for i in range(3):
        for j in range(i + 1, 3):
            for si in (1, -1):
                for sj in (1, -1):
                    k = 3 - i - j; pts = []
                    for ci, cj in ((si * Q, sj), (si, sj * Q)):
                        for ck in (1, -1):
                            p = [0, 0, 0]; p[i] = ci; p[j] = cj; p[k] = ck; pts.append(p)
                    add(pts)
    for sx in (1, -1):
        for sy in (1, -1):
            for sz in (1, -1):
                add([[sx * Q, sy, sz], [sx, sy * Q, sz], [sx, sy, sz * Q]])
    T = Q + 5.0                                          # tips on one sphere (point length 2.5 edges)
    ry, rx = rot
    def view(p):
        x, y, z = p
        x, z = x * math.cos(ry) + z * math.sin(ry), -x * math.sin(ry) + z * math.cos(ry)
        y, z = y * math.cos(rx) - z * math.sin(rx), y * math.sin(rx) + z * math.cos(rx)
        return (x, y, z)
    k = size / T
    tris = []
    for pts, nrm in faces:
        tip = [v * T for v in nrm]
        for i in range(len(pts)):
            t3 = [view(tip), view(pts[i]), view(pts[(i + 1) % len(pts)])]
            e1 = [t3[1][j] - t3[0][j] for j in range(3)]; e2 = [t3[2][j] - t3[0][j] for j in range(3)]
            nz = e1[0] * e2[1] - e1[1] * e2[0]
            tris.append((sum(p[2] for p in t3) / 3, t3, nz))
    dl, dg = ImageDraw.Draw(lines), ImageDraw.Draw(glow)
    rnd = random.Random(seed)
    w = max(1, int(1.4 * S))
    for _, t3, nz in sorted(tris, key=lambda t: t[0]):
        pts = [(cx + p[0] * k, cy - p[1] * k) for p in t3]
        # cover what lies behind, then draw the edges; brighter towards the viewer
        shade = 0.5 + 0.5 * max(0, min(1, (sum(p[2] for p in t3) / 3 / T + 1) / 2))
        dl.polygon(pts, fill=(24, 26, 50, 255))
        dl.line(pts + [pts[0]], fill=GOLD + (int(70 + 120 * shade),), width=w, joint='curve')
        # a few glowing little stars on the faces turned to the viewer
        dg.polygon(pts, fill=(0, 0, 0, 0))            # clear the glow of faces behind
        if nz > 0:
            for x, y, r, big in scatter(pts, rnd, 2, size * 0.035, size * 0.012, size * 0.15):
                dg.polygon(sparkle(x, y, r * 1.1), fill=GLOW + (int(255 * shade),))


def title(d, x, y, f):
    for part, col in (('Star-', CREAM), ('O', GOLD), ('-Matic', CREAM)):
        d.text((x, y), part, font=f, fill=col)
        x += d.textlength(part, font=f)


def card_text(img, W, H):
    """the profile card's text, laid out like the Kerf-O-Matic card (u = H / 400)"""
    d = ImageDraw.Draw(img)
    u = H / 400
    x = 46 * u * S
    fo, ft, fd, fg = font(round(11.5 * u), 1), font(round(66 * u), 1), font(round(17 * u), 0), font(round(11.5 * u), 1)
    desc = ['Window stars and 25-point advent stars', 'to cut, fold and glue – in your browser.']
    tags = ['Cut-out patterns', '3D & light view', 'Construction plans']
    lh = 17 * u * 1.38 * S
    hgt = 11.5 * u * S + 14 * u * S + 66 * u * S + 18 * u * S + lh * len(desc) + 22 * u * S + (11.5 + 10) * u * S
    y = (H * S - hgt) / 2
    spaced(d, (x, y), 'LASER-CUT PAPER STARS', fo, GOLD, 11.5 * u * 0.22)
    y += 11.5 * u * S + 14 * u * S
    title(d, x, y - 8 * u * S, ft)
    y += 66 * u * S + 18 * u * S
    for line in desc:
        d.text((x, y), line, font=fd, fill=SUB); y += lh
    y += 22 * u * S - (lh - 17 * u * S)
    ph = (11.5 + 10) * u * S
    for t in tags:
        tw = d.textlength(t, font=fg); pad = 11 * u * S
        d.rounded_rectangle([x, y, x + tw + 2 * pad, y + ph], radius=ph / 2, fill=(19, 25, 52), outline=(70, 78, 112), width=max(1, int(u * S * 0.6)))
        d.text((x + pad, y + ph / 2), t, font=fg, fill=CREAM, anchor='lm')
        x += tw + 2 * pad + 8 * u * S


def compose(W, H, layout):
    W2, H2 = W * S, H * S
    img = Image.new('RGB', (W2, H2), BG)
    # warm glow behind the graphic
    halo = Image.new('L', (W2, H2), 0)
    hd = ImageDraw.Draw(halo)
    gx, gy, gr = [v * S for v in layout['halo']]
    hd.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=70)
    halo = halo.filter(ImageFilter.GaussianBlur(gr * 0.45))
    img = Image.composite(Image.new('RGB', (W2, H2), (92, 62, 48)), img, halo)
    lines = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    glow = Image.new('RGBA', (W2, H2), (0, 0, 0, 0))
    # a field of little sparkles and dots that thickens towards the stars
    dg0 = ImageDraw.Draw(glow); rnd = random.Random(21)
    fx0, fx1 = layout['field'][0] * S, layout['field'][1] * S
    for _ in range(layout['field'][2]):
        t = rnd.random() ** 0.55                         # more of them to the right
        x = fx0 + t * (fx1 - fx0); y = rnd.random() * H2
        a = int(255 * (0.25 + 0.75 * t) * (0.5 + 0.5 * rnd.random()))
        if rnd.random() < 0.3:
            r = (3 + 4 * rnd.random()) * S; dg0.polygon(sparkle(x, y, r), fill=GLOW + (a,))
        else:
            r = (1 + 1.8 * rnd.random()) * S; dg0.ellipse([x - r, y - r, x + r, y + r], fill=GLOW + (a,))
    ax, ay, ar = [v * S for v in layout['advent']]
    wx, wy, wr = [v * S for v in layout['window']]
    advent_star(lines, glow, ax, ay, ar)
    # the window star in front: cover the advent star where it overlaps
    window_star(lines, glow, wx, wy, wr)
    # fade in from the left, like Kerf-O-Matic's pattern
    f0, f1 = layout['fade'][0] * S, layout['fade'][1] * S
    mask = Image.new('L', (W2, H2), 0)
    md = ImageDraw.Draw(mask)
    for x in range(int(f0), W2):
        md.line([(x, 0), (x, H2)], fill=int(255 * min(1, (x - f0) / (f1 - f0)) ** 1.4))
    glow_soft = glow.filter(ImageFilter.GaussianBlur(9 * S))
    glow_wide = glow.filter(ImageFilter.GaussianBlur(26 * S))
    for layer, strength in ((glow_wide, 0.55), (glow_soft, 0.9)):
        a = ImageChops.multiply(layer.split()[3], mask).point(lambda v: int(v * strength))
        img = Image.composite(Image.new('RGB', (W2, H2), (255, 150, 60)), img, a)
    a = ImageChops.multiply(lines.split()[3], mask)
    img = Image.composite(lines.convert('RGB'), img, a)
    a = ImageChops.multiply(glow.split()[3], mask)
    img = Image.composite(Image.new('RGB', (W2, H2), (255, 236, 190)), img, a)
    # text
    d = ImageDraw.Draw(img)
    if layout.get('card'):
        card_text(img, W, H)
        return img.resize((W, H), Image.LANCZOS)
    L = layout['text']
    spaced(d, (L['x'] * S, L['eyebrow'] * S), 'LASER-CUT PAPER STARS', font(L['eb'], 1), GOLD, L['eb'] * 0.2)
    title(d, L['x'] * S, L['title'] * S, font(L['ts'], 1))
    for i, line in enumerate(L['sub']):
        d.text((L['x'] * S, (L['subY'] + i * L['ss'] * 1.3) * S), line, font=font(L['ss'], 0), fill=SUB)
    if L.get('pills'):
        x = L['x'] * S; y = L['pillY'] * S; f = font(L['ps'], 1); ph = L['ps'] * 2.3 * S
        for t in L['pills']:
            tw = d.textlength(t, font=f); pad = L['ps'] * 0.95 * S
            d.rounded_rectangle([x, y, x + tw + 2 * pad, y + ph], radius=ph / 2, fill=(19, 25, 52), outline=(52, 62, 104), width=S)
            d.text((x + pad, y + ph / 2), t, font=f, fill=CREAM, anchor='lm')
            x += tw + 2 * pad + 12 * S
    if L.get('url'):
        d.text((L['x'] * S, L['urlY'] * S), 'sonarkon.github.io/star-o-matic', font=font(L['us'], 0), fill=MUTED)
    return img.resize((W, H), Image.LANCZOS)


social = compose(1280, 640, {
    'halo': (1000, 340, 360), 'window': (930, 300, 318), 'advent': (1180, 470, 168), 'fade': (560, 840), 'field': (600, 1280, 160),
    'text': {'x': 72, 'eyebrow': 150, 'eb': 22, 'title': 186, 'ts': 104, 'subY': 340, 'ss': 30,
             'sub': ['Window stars and 25-point advent stars', 'to cut, fold and glue – in your browser.'],
             'pillY': 466, 'ps': 17, 'pills': ['Cut-out patterns', '3D & light view', 'SVG · PDF · PNG'],
             'urlY': 576, 'us': 20, 'url': True}})
social.save(f'{OUT}/social-preview.png', optimize=True)
banner = compose(2560, 640, {
    'halo': (2040, 330, 380), 'window': (1960, 310, 340), 'advent': (2250, 460, 190), 'fade': (900, 1650), 'field': (900, 2560, 520),
    'text': {'x': 128, 'eyebrow': 186, 'eb': 26, 'title': 232, 'ts': 118, 'subY': 405, 'ss': 38,
             'sub': ['Paper stars to laser-cut, fold and glue – in your browser.']}})
banner.save(f'{OUT}/readme-banner.png', optimize=True)
card = compose(1600, 800, {
    'card': True, 'halo': (1300, 400, 430), 'window': (1300, 385, 372), 'advent': (1520, 610, 190),
    'fade': (520, 1000), 'field': (480, 1600, 210)})
card.convert('RGB').save(f'{OUT}/card.jpg', quality=90, optimize=True)
print('ok')
