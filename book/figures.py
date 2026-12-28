"""The drawings: a plate for each number, made of its own multiples, and a small figure for each fact."""
import io, math

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

# the colour that the tradition gives each number, for the dark plates, and a dark one like it for ink on white
COLOUR = {1: ("#ff6147", "#a92a16"), 2: ("#ff9a3a", "#a04d00"), 3: ("#ffdc45", "#7d6200"), 4: ("#6bd977", "#22702c"), 5: ("#5ab2ff", "#1a5d9c"), 6: ("#8f8bff", "#4540a8"), 7: ("#cb8cff", "#7434a3"), 8: ("#ff9cc8", "#a92f69"), 9: ("#ecbd55", "#83600c"), 11: ("#d3dbe3", "#56616c"), 22: ("#ffffff", "#444444"), 33: ("#ece4cf", "#6c6249")}
DARK = "#0a0a08"


def plate(n, font, wide=1240, high=1759):
    """A big numeral. The small figures it is made of are the multiples of the number, in order."""
    bright = COLOUR[n][0]
    cw, ch, size = 20, 31, 33
    cols, rows = math.ceil(wide / cw), math.ceil(high / ch)
    big = ImageFont.truetype(font, 1500 if n < 10 else 1010)
    mask = Image.new("L", (wide, high))
    d = ImageDraw.Draw(mask)
    x0, y0, x1, y1 = d.textbbox((0, 0), str(n), font=big, stroke_width=26)
    d.text(((wide - x1 - x0) / 2, (high - y1 - y0) / 2), str(n), font=big, fill=255, stroke_width=26)
    text, k = "", n
    while len(text) < cols * rows:
        text, k = text + str(k) + " ", k + n
    small = ImageFont.truetype(font, size)
    lit, dim = Image.new("L", (wide, high)), Image.new("L", (wide, high))
    a, b = ImageDraw.Draw(lit), ImageDraw.Draw(dim)
    for i, c in enumerate(text[:cols * rows]):
        x, y = i % cols * cw, i // cols * ch
        on = mask.getpixel((min(wide - 1, x + cw // 2), min(high - 1, y + ch // 2))) > 127
        (a if on else b).text((x, y - 2), c, font=small, fill=255 if on else 62)
    im = Image.new("RGB", (wide, high), DARK)
    glow = ImageChops.lighter(lit.filter(ImageFilter.GaussianBlur(26)).point(lambda v: min(255, int(v * 0.75))), lit.filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * 0.55)))
    colour = Image.new("RGB", im.size, bright)
    for m in (dim, glow, lit):
        im.paste(colour, (0, 0), m)
    out = io.BytesIO()
    im.save(out, "JPEG", quality=80, optimize=True)
    return out.getvalue()


def svg(w, h, body, wide=None):
    return f'<svg class="fig" viewBox="0 0 {w} {h}" style="width:{wide or w}mm">{body}</svg>'


text = lambda x, y, t, size=4, extra="": f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" {extra}>{t}</text>'
dot = lambda x, y, r=1.6, extra="": f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" {extra}/>'
line = lambda *p: '<polyline class="l" points="' + " ".join(f"{x:.2f},{y:.2f}" for x, y in p) + '"/>'
ring = lambda n, r, cx, cy, turn=-90: [(cx + r * math.cos(math.radians(turn + 360 * i / n)), cy + r * math.sin(math.radians(turn + 360 * i / n))) for i in range(n)]
shut = lambda p: line(*p, p[0])


def f1():
    h = [100 * math.log10(1 + 1 / d) for d in range(1, 10)]
    return svg(100, 34, "".join(f'<rect x="{4 + 10.4 * i}" y="{27 - v * 0.75:.2f}" width="7.6" height="{v * 0.75:.2f}" class="{"on" if i == 0 else ""}"/>' + text(7.8 + 10.4 * i, 32.5, i + 1) + text(7.8 + 10.4 * i, 25.7 - v * 0.75, f"{v:.0f}%", 2.8) for i, v in enumerate(h)))


def f2():
    out = ""
    for (x, y), n in zip(ring(6, 15, 50, 20), (1, 2, 4, 8, 7, 5)):
        out += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" class="o"/>' + text(x, y + 1.8, n, 5)
    for a in range(6):
        t = -60 + 60 * a
        p = [(50 + r * math.cos(math.radians(t + s)), 20 + r * math.sin(math.radians(t + s))) for r, s in ((13.6, -4), (14.9, 5), (16.2, -4))]
        out += line(*p)
    return svg(100, 40, out)


def f3():
    out, x = "", 8
    for n in (2, 3, 4, 5):
        out += "".join(dot(x + n * 2.4 - r * 2.4 + c * 4.8, 4 + r * 4.2) for r in range(n) for c in range(r + 1)) + text(x + n * 2.4, 29, n * (n + 1) // 2)
        x += n * 4.8 + 7
    return svg(100, 31, out)


def f4():
    out, x = "", 1
    for w, n in (("twenty-three", 11), ("eleven", 6), ("six", 3), ("three", 5), ("five", 4), ("four", 4)):
        ww = len(w) * 1.95 + 3
        out += f'<rect class="o{" on" if w == "four" else ""}" x="{x}" y="3" width="{ww:.1f}" height="8" rx="1.5"/>' + text(x + ww / 2, 8.2, w, 3.4) + (text(x + ww + 2.2, 8.4, "→", 4) if w != "four" else "")
        x += ww + 4.6
    return svg(112, 13, out)


def f5():
    def solid(points, edges, cx, name):
        return "".join(line((cx + 8.5 * points[a][0], 11 + 8.5 * points[a][1]), (cx + 8.5 * points[b][0], 11 + 8.5 * points[b][1])) for a, b in edges) + text(cx, 25, name, 3.2)

    def seen(vs, near):         # turn a solid a little, and join the corners that are next to each other
        ax, ay = 0.42, 0.5
        out = []
        for x, y, z in vs:
            x, z = x * math.cos(ay) + z * math.sin(ay), -x * math.sin(ay) + z * math.cos(ay)
            y, z = y * math.cos(ax) - z * math.sin(ax), y * math.sin(ax) + z * math.cos(ax)
            out.append((x, y, z))
        r = max(math.dist(v, (0, 0, 0)) for v in out)
        side = min(math.dist(a, b) for a in vs for b in vs if a != b)
        e = [(i, j) for i in range(len(vs)) for j in range(i) if abs(math.dist(vs[i], vs[j]) - side) < 1e-6]
        assert len(e) == near
        return [(x / r, y / r) for x, y, z in out], e
    g, s = (1 + 5 ** 0.5) / 2, (-1, 1)
    solids = [("4 faces", [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], 6), ("6", [(a, b, c) for a in s for b in s for c in s], 12), ("8", [(a, 0, 0) for a in s] + [(0, a, 0) for a in s] + [(0, 0, a) for a in s], 12),
              ("12", [(a, b, c) for a in s for b in s for c in s] + [p for a in s for b in s for p in ((0, a / g, b * g), (a / g, b * g, 0), (a * g, 0, b / g))], 30), ("20", [p for a in s for b in s for p in ((0, a, b * g), (a, b * g, 0), (a * g, 0, b))], 30)]
    return svg(106, 27, "".join(solid(*seen(v, n), 11 + 21 * i, name) for i, (name, v, n) in enumerate(solids)))


def f6():
    out = ""
    for r in range(3):
        for c in range(9 - r % 2):
            out += '<polygon class="' + ("on" if (r, c) in ((1, 3), (1, 4), (0, 4)) else "o") + '" points="' + " ".join(f"{x:.2f},{y:.2f}" for x, y in ring(6, 5.6, 11 + 9.7 * c + 4.85 * (r % 2), 6.5 + 8.4 * r)) + '"/>'
    return svg(100, 30, out)


def f7():
    rows = "".join(text(29 + 42 * (i // 3), 6 + 6.4 * (i % 3), f"× {k}  &#160;<tspan class='b'>{142857 * k}</tspan>", 4.3) for i, k in enumerate((2, 3, 4, 5, 6, 7)))
    return svg(100, 21, rows)


def f8():
    def cube(x, y, s):
        a = s * 0.5
        return line((x, y), (x + s, y), (x + s, y + s), (x, y + s), (x, y)) + line((x, y), (x + a, y - a), (x + s + a, y - a), (x + s, y)) + line((x + s + a, y - a), (x + s + a, y + s - a), (x + s, y + s))
    big = ""
    x, y, s = 62, 12, 7
    a = s * 0.5
    for i in range(3):
        big += line((x + i * s, y), (x + i * s, y + 2 * s)) + line((x, y + i * s), (x + 2 * s, y + i * s)) + line((x + i * s, y), (x + i * s + 2 * a, y - 2 * a)) + line((x + i * a, y - i * a), (x + 2 * s + i * a, y - i * a)) + line((x + 2 * s + i * a, y - i * a), (x + 2 * s + i * a, y - i * a + 2 * s)) + line((x + 2 * s, y + i * s), (x + 2 * s + 2 * a, y + i * s - 2 * a))
    flat = line((34, 12), (48, 12), (48, 26), (34, 26), (34, 12)) + line((41, 12), (41, 26)) + line((34, 19), (48, 19))
    return svg(100, 32, line((12, 26), (26, 26)) + dot(12, 26, 1) + dot(19, 26, 1) + dot(26, 26, 1) + flat + big + text(19, 31, 2) + text(41, 31, 4) + text(69, 31, 8))


def f9():
    return svg(100, 15, "".join(f'<rect class="o" x="{0.5 + 11.1 * i:.1f}" y="1" width="9.6" height="12.5" rx="1"/>' + text(5.3 + 11.1 * i, 6.4, 9 * (i + 1), 4.2) + text(5.3 + 11.1 * i, 11.6, "+".join(str(9 * (i + 1))), 3) for i in range(9)))


def f11():
    return svg(100, 27, "".join(text(50, 5 + 6.4 * i, f"{'1' * k} × {'1' * k} = <tspan class='b'>{int('1' * k) ** 2}</tspan>", 4.4) for i, k in enumerate((2, 3, 4, 5))))


def f22():
    r = 12
    return svg(100, 28, f'<circle class="o" cx="50" cy="14" r="{r}"/>' + "".join(line((50 + r * math.cos(t), 14 + r * math.sin(t)), (50 + (r + 1.4) * math.cos(t), 14 + (r + 1.4) * math.sin(t))) for t in (2 * math.pi * i / 22 for i in range(22))) + "".join(line((38 + 24 * i / 7, 12.8), (38 + 24 * i / 7, 15.2)) for i in range(8)) + line((38, 14), (62, 14)) + text(50, 11.3, 7) + text(69.5, 15.5, 22))


def f33():
    return svg(100, 34, "".join(f'<circle class="o" cx="50" cy="17" r="{r}"/>' for r in (16, 14.7, 13.4, 12.1, 10.8, 9.5)) + '<circle class="on" cx="50" cy="17" r="6.6"/>' + dot(50, 17, 0.8, 'fill="#fff" class="w"') + text(50, 14.6, "33 1/3", 2.6, 'class="w"'))


FACT = {1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6, 7: f7, 8: f8, 9: f9, 11: f11, 22: f22, 33: f33}
