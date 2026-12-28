"""The beginner's book: how to add people up, and what each number is supposed to mean.

    python3 book/make.py [--keep]      writes landing/public/numeron-book.pdf (92 pages of A5) and landing/public/book.webp

The words are in numbers.txt and pages.py, the sums in sums.py (check.mjs compares those with the app's own), and the
drawings in figures.py. It needs Pillow, fonttools with brotli, pypdf, Chrome (set CHROME to its path if it is elsewhere),
pdftotext, pdftoppm, and `pnpm install` for the lettering.
It fails if a page does not fit, if any of a number's words are missing, or if a page is not where the text says it is.
"""
import base64, html, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

from fontTools.ttLib import TTFont
from PIL import Image
from pypdf import PdfReader, PdfWriter

import pages
from figures import COLOUR, DARK, FACT, plate

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "landing", "public", "numeron-book.pdf")
FONTS = os.path.join(ROOT, "landing", "node_modules", "@fontsource")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
PAGES = 92
FIELDS = ["means", "light", "truth", "shadow", "asked", "apart", "do", "company", "day", "name", "heart", "face", "year", "house", "fact"]
PLACES = [("day", "Your Birthday number"), ("name", "Your name"), ("heart", "Your heart"), ("face", "Your face"), ("year", "Your year"), ("house", "Your house")]


def numbers():
    out = {}
    for block in re.split(r"^# ", open(os.path.join(HERE, "numbers.txt"), encoding="utf8").read(), flags=re.M)[1:]:
        n, *lines = block.strip().split("\n")
        out[int(n)] = d = dict(line.split(": ", 1) for line in lines)
        assert list(d) == FIELDS, n
    assert list(out) == list(COLOUR)
    return out


NUMBERS = numbers()


def curl(t):
    """Straight quotes in the files, printers' quotes on the page. Tags are left alone."""
    parts = re.split(r"(<[^>]+>)", t)
    for k in range(0, len(parts), 2):
        shut = k and parts[k - 1].startswith("</")      # a quote straight after </i> ends what was said
        p = re.sub(r'([\s(])"' if shut else r'(^|[\s(])"', r"\1“", parts[k]).replace('"', "”").replace("'", "’")
        # a short sum stays on one line
        parts[k] = re.sub(r"(?<![\d,.])\d[\d,]*(?: [+×÷=−] \d[\d,]*){1,5}(?! [+×÷=−])", lambda m: m[0].replace(" ", "\u00a0"), p)
    return re.sub(r"(\d) ([+×−]) (\d+) = <b>(?=\d)", "\\1\u00a0\\2\u00a0\\3\u00a0=\u00a0<b>", "".join(parts))


def number(n, d):
    q, a = d["asked"].split(" | ")
    title, fact = d["fact"].split(" | ")
    return [
        (f"p{n}", f"plate n{n}", f'<img src="PLATE{n}" alt="The number {n}">'),
        (f"n{n}", f"num n{n}", f"""<h2><small>{n}</small> {d['means']}</h2><p class="company">{d['company']}</p>
<h3>Light</h3><p>{d['light']}</p><h3>Truth</h3><p>{d['truth']}</p><h3>Shadow</h3><p>{d['shadow']}</p>
<div class="asked"><p><b>{q}</b></p><p>{a}</p></div>"""),
        (f"w{n}", f"num where n{n}", f"""<h2>If you find {"an" if n in (8, 11) else "a"} {n} elsewhere</h2><dl>{"".join(f"<dt>{label}</dt><dd>{d[k]}</dd>" for k, label in PLACES)}</dl>
<h3>Easily mixed up</h3><p>{d['apart']}</p><h3>If you want something to do</h3><p>{d['do']}</p>"""),
        (f"f{n}", f"num fact n{n}", f"<h2>{title}</h2>{fact.replace('{fig}', FACT[n]())}"),
    ]


def book():
    out = pages.before({n: d["means"] for n, d in NUMBERS.items()})
    for n, d in NUMBERS.items():
        out += number(n, d)
    out += pages.after()
    at = {i: k + 1 for k, (i, _, _) in enumerate(out)}
    assert len(at) == len(out) and all(at[f"p{n}"] % 2 == 0 for n in NUMBERS)      # a plate faces its words
    contents = '<ul class="contents">' + "".join(f'<li><a href="#{i}"><span>{t}</span><i></i><b>{at[i]}</b></a></li>' for i, t in pages.CONTENTS) + "</ul>"
    body = "".join(f'<section class="{c}" id="{i}">{curl(t.replace("@CONTENTS@", contents))}</section>\n' for i, c, t in out)
    body = re.sub(r"@(\w+)@", lambda m: f'<a href="#{m[1]}">{at[m[1]]}</a>', body)
    return out, at, body


def b64(path_or_bytes, kind):
    b = path_or_bytes if isinstance(path_or_bytes, bytes) else open(path_or_bytes, "rb").read()
    return f"data:{kind};base64," + base64.b64encode(b).decode()


CSS = """
@page { size: 148mm 210mm; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html { -webkit-print-color-adjust: exact; }
body { font: 10.2pt/14.6pt 'CP', monospace; color: #1d1a12; --ink: #8a4b00; --pale: #fbf1dc; }
section { width: 148mm; height: 210mm; padding: 17mm 16mm 20mm; break-after: page; position: relative; overflow: hidden; }
section:last-child { break-after: auto; }
section::after { content: attr(data-n); position: absolute; bottom: 9mm; left: 0; right: 0; text-align: center; font: 9pt 'STM'; color: #8f877a; }
h1, h2, h3, th, .part, .company, dt, .fig text { font-family: 'STM', monospace; font-weight: 400; }
h2 { font-size: 20pt; line-height: 24pt; color: var(--ink); margin-bottom: 3mm; }
h3 { font-size: 12.5pt; line-height: 16pt; color: var(--ink); margin: 3.6mm 0 .8mm; }
p { margin-bottom: 2.4mm; } a { color: inherit; text-decoration: none; } p a { text-decoration: underline; text-decoration-color: #c9b48a; text-underline-offset: 2px; }
.part { color: #7a7264; font-size: 11pt; margin: -2mm 0 3.6mm; }
ul, ol { margin: 0 0 2.4mm 6mm; } li { margin-bottom: 1.2mm; } ul { list-style: none; } ul li { position: relative; } section:not(.glance) ul:not([class]) > li::before { content: '·'; position: absolute; left: -4.4mm; color: var(--ink); font-weight: 700; }
ul.tight { margin-left: 0; } ul.tight li { padding-left: 19mm; text-indent: -19mm; } ul.steps { margin-left: 0; } ul.steps li { margin-bottom: 2mm; }
table { border-collapse: collapse; } td, th { text-align: left; vertical-align: top; }
.sum, .plain { width: 100%; margin: 1.5mm 0 3.4mm; font-size: 9.6pt; line-height: 13pt; } .sum td, .sum th, .plain td, .plain th { border-bottom: .25mm solid #e2d3b2; padding: 1.1mm 2.5mm 1.1mm 0; }
.sum th, .plain th { color: var(--ink); white-space: nowrap; } .sum td:last-child { text-align: right; padding-right: 1mm; font-size: 11.5pt; } .sum .all td, .sum .all th { border-bottom: 0; background: var(--pale); } .sum .all th { padding-left: 1.5mm; } .sum td:nth-child(2) { white-space: nowrap; }
.letters { margin: 1mm 0 3mm; } .letters td { width: 8mm; text-align: center; border: .25mm solid #d9c79f; font-size: 11pt; padding: 1mm 0 .6mm; } .letters b { display: block; color: var(--ink); font-size: 12pt; } .letters .gap { border: 0; width: 2mm; } .letters .off { color: #c9c2b4; border-color: #ece5d5; }
.nine { width: 100%; margin: 1mm 0 3.4mm; } .nine td, .nine th { text-align: center; border: .25mm solid #d9c79f; padding: 1.2mm 0; width: 11.11%; font-size: 12pt; } .nine th { background: var(--ink); color: #fff; border-color: var(--ink); }
.groups { margin: 0 0 3mm; width: 100%; columns: 2; display: block; } .groups tbody { display: block; } .groups tr { display: block; break-inside: avoid; padding: .7mm 0; } .groups th { color: var(--ink); width: 9mm; font-size: 12.5pt; } .groups td { letter-spacing: .5mm; }
.script { display: grid; grid-template-columns: repeat(7, 1fr); gap: 1.2mm; margin: 1mm 0 3.4mm; } .script li { border: .25mm solid #d9c79f; text-align: center; font-size: 7.4pt; line-height: 9.4pt; margin: 0; padding: .8mm 0 .6mm; } .script b { display: block; font: 400 15pt/20pt 'Arial Hebrew', 'Geeza Pro', 'Arial', serif; } .script i { display: block; font-style: normal; font-size: 9pt; color: var(--ink); font-weight: 700; }
.he, .ar { font-family: 'Arial Hebrew', 'Geeza Pro', 'Arial', serif; font-size: 11.5pt; }
.loshu { margin: 1mm auto 2.6mm; } .loshu td { width: 13mm; height: 8.6mm; text-align: center; vertical-align: middle; border: .3mm solid var(--ink); font: 15pt 'STM'; }
.years, .pairs { width: 100%; margin: 1mm 0 2.6mm; table-layout: fixed; font-size: 9.4pt; line-height: 11.6pt; } .years td, .years th, .pairs td, .pairs th { text-align: center; border: .25mm solid #e2d3b2; padding: .7mm 0; } .years th, .pairs th { background: var(--pale); color: var(--ink); }
.pairs td { padding: .8mm 0; } #tables td, #tables th { padding: .3mm 0; } #tables h3 { margin-top: 2.4mm; } .pairs .clash { background: var(--ink); color: #fff; font-weight: 700; } .pairs .same { background: var(--pale); }
.two { columns: 2; margin-left: 0; font-size: 9.4pt; line-height: 13pt; } .two li { break-inside: avoid; padding-left: 7mm; } .two li b { position: absolute; left: 0; color: var(--ink); }
.cover, .plate, .twelve, .back { background: %(dark)s; color: #ffb000; padding: 0; } .plate img, .cover img, .back img { width: 148mm; height: 210mm; display: block; position: absolute; inset: 0; } .cover::after, .plate::after, .twelve::after, .back::after, .mine::after { content: none; }
.cover h1 { position: absolute; top: 22mm; left: 0; right: 0; text-align: center; font-size: 45pt; line-height: 50pt; letter-spacing: 3.4mm; text-indent: 3.4mm; text-shadow: 0 0 3mm rgba(255,176,0,.55); z-index: 1; } .cover .sub, .cover .by { position: absolute; left: 0; right: 0; text-align: center; font-family: 'STM'; z-index: 1; } .cover .sub { top: 42mm; font-size: 17pt; line-height: 22pt; color: #ffd970; } .cover .by { bottom: 16mm; font-size: 13pt; color: #ffd970; }
.twelve { display: flex; align-items: center; padding: 0 22mm; } .twelve h2 { color: #ffb000; font-size: 30pt; line-height: 34pt; } .twelve .part { color: #ffd970; margin-top: 0; } .twelve p { color: #ffd970; }
.mine { display: flex; align-items: center; text-align: center; } .mine > div { width: 100%; } .line { border-bottom: .3mm solid #b99b5a; height: 14mm; margin: 0 8mm 14mm; } .box { border: .5mm solid var(--ink); width: 34mm; height: 40mm; margin: 3mm auto 14mm; }
.contents { margin: 0; } .contents ul { margin: 0; } .contents li { margin: 0 0 3.6mm; } .contents li a { display: flex; align-items: baseline; gap: 2mm; } .contents li i { flex: 1; border-bottom: .3mm dotted #b9ac91; } .contents li b { color: var(--ink); }
.glance ul { margin: 0 0 4mm; } .glance li { border-bottom: .25mm solid #e2d3b2; padding: 1.5mm 0; margin: 0; } .glance li b { font: 17pt/18pt 'STM'; color: var(--ink); display: inline-block; width: 14mm; vertical-align: -1mm; } .glance li span { position: absolute; right: 0; top: 2.4mm; color: #8f877a; font-size: 9pt; }
.blank { width: 100%; margin-bottom: 7mm; } .blank td, .blank th { border: .25mm solid #cdb98d; height: 8.4mm; vertical-align: middle; padding-left: 2mm; } .blank th { width: 20mm; color: var(--ink); } .blank .small { width: 16mm; } .blank .big { border: .6mm solid var(--ink); }
.people { width: 100%; } .people td, .people th { border: .25mm solid #cdb98d; } .people td { height: 9mm; } .people th { color: var(--ink); font-size: 9pt; padding: 1mm 1.5mm; width: 13mm; } .people th:first-child { width: auto; } .people th:nth-child(2) { width: 25mm; }
.script.he { grid-template-columns: repeat(8, 1fr); } .people + p { margin-top: 3mm; } .plain td:nth-child(2) { white-space: nowrap; } .num { font-size: 10.8pt; line-height: 15.2pt; } .num h2 { line-height: 24pt; } .num h2 small { font-size: 31pt; margin-right: 1mm; vertical-align: -.6mm; } .company { color: #7a7264; font-size: 10pt; margin: -1mm 0 0; } .asked { background: var(--pale); padding: 3mm 4mm 1mm; margin-top: 4mm; border-left: 1mm solid var(--ink); }
dl { margin-bottom: 3mm; } dt { color: var(--ink); font-size: 11.5pt; margin-top: 2.6mm; }
.fig { display: block; max-width: 100%; margin: 3mm auto 4mm; } .fig text { text-anchor: middle; fill: #1d1a12; } .fig rect, .fig circle, .fig polygon { fill: var(--ink); opacity: 1; } .fig rect:not(.on):not(.o) { opacity: .38; } .fig .o { fill: none; stroke: var(--ink); stroke-width: .35; } .fig .on { fill: var(--ink); stroke: var(--ink); stroke-width: .35; } .fig .l { fill: none; stroke: var(--ink); stroke-width: .4; stroke-linejoin: round; stroke-linecap: round; } .fig .b { fill: var(--ink); } .fig .w { fill: #fff; } .fig rect.o.on + text, .fig text.w { fill: #fff; }
.tale p { margin-bottom: 2.8mm; } .cont { padding-top: 0; }
""".replace("%(dark)s", DARK)


def page(body, at, font):
    with ThreadPoolExecutor(6) as many:
        plates = dict(zip(NUMBERS, many.map(lambda n: plate(n, font), NUMBERS)))
    for n, p in plates.items():
        body = body.replace(f'"PLATE{n}"', f'"{b64(p, "image/jpeg")}"')
    face = lambda name, path, more="": f"@font-face {{ font-family: '{name}'; src: url({b64(os.path.join(FONTS, path), 'font/woff2')}); {more} }}\n"
    css = face("STM", "share-tech-mono/files/share-tech-mono-latin-400-normal.woff2") + "".join(face("CP", f"courier-prime/files/courier-prime-latin-{w}-{s}.woff2", f"font-weight: {w}; font-style: {s};") for w in (400, 700) for s in ("normal", "italic"))
    tint = "".join(f".n{n} {{ --ink: {ink}; --pale: color-mix(in srgb, {ink} 9%, #fff); }}" for n, (_, ink) in COLOUR.items())
    for i, n in at.items():
        body = body.replace(f' id="{i}">', f' id="{i}" data-n="{n}">', 1)
    cover = f'<img src="{b64(plate_cover(font), "image/jpeg")}" alt="">'
    body = body.replace('id="cover" data-n="1">', 'id="cover" data-n="1">' + cover, 1).replace(f'id="back" data-n="{PAGES}">', f'id="back" data-n="{PAGES}">' + cover, 1)
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>NUMERON: adding people up, a book for beginners</title><style>{css}{CSS}{tint}</style></head><body>{body}</body></html>'


def plate_cover(font):
    """The twelve numbers in their colours, one row for each, over the digits falling."""
    import io, random
    from PIL import ImageDraw, ImageFilter, ImageFont
    r = random.Random(9)
    im = Image.new("RGB", (1240, 1759), DARK)
    d, small, big = ImageDraw.Draw(im), ImageFont.truetype(font, 30), ImageFont.truetype(font, 250)
    for x in range(8, 1240, 26):
        start, long = r.randrange(-400, 1759), r.randrange(300, 1300)
        for k in range(long // 30):
            v = k * 30 / long
            d.text((x, start + k * 30), str(r.randrange(10)), font=small, fill=(int(10 + 62 * v), int(10 + 42 * v), 8))
    lit = Image.new("RGB", im.size)
    e = ImageDraw.Draw(lit)
    for k, n in enumerate(COLOUR):
        x, y = 250 + 370 * (k % 3), 640 + 262 * (k // 3)
        e.text((x, y), str(n), font=big, fill=COLOUR[n][0], anchor="mm", stroke_width=3, stroke_fill=COLOUR[n][0])
    shade = lit.convert("L").point(lambda v: 255 if v else 0).filter(ImageFilter.GaussianBlur(34)).point(lambda v: min(255, v * 2))
    im.paste(Image.new("RGB", im.size, DARK), (0, 0), shade)
    top = Image.new("L", im.size)
    ImageDraw.Draw(top).rectangle((0, 120, 1240, 470), fill=235)
    ImageDraw.Draw(top).rectangle((330, 1570, 910, 1670), fill=235)
    im.paste(Image.new("RGB", im.size, DARK), (0, 0), top.filter(ImageFilter.GaussianBlur(40)))
    from PIL import ImageChops
    im = ImageChops.lighter(ImageChops.lighter(im, lit.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .8))), lit)
    out = io.BytesIO()
    im.save(out, "JPEG", quality=84, optimize=True)
    return out.getvalue()


plain = lambda t: re.sub(r"[\s-]+", "", html.unescape(re.sub("<[^>]+>", "", t)))


def main():
    out, at, body = book()
    with tempfile.TemporaryDirectory() as tmp:
        font = os.path.join(tmp, "stm.ttf")
        f = TTFont(os.path.join(FONTS, "share-tech-mono/files/share-tech-mono-latin-400-normal.woff2"))
        f.flavor = None
        f.save(font)
        src, new = os.path.join(tmp, "b.html"), os.path.join(tmp, "b.pdf")
        # a page that is too long is found by looking, as the page itself would hide it
        spill = """<script>document.fonts.ready.then(() => { for (const s of document.querySelectorAll('section')) { if (s.matches('.cover, .plate, .back')) continue; const b = s.getBoundingClientRect(), foot = b.bottom - 53, side = b.right - 40; let low = 0, wide = 0; for (const e of s.querySelectorAll('*')) { const r = e.getBoundingClientRect(); low = Math.max(low, r.bottom); wide = Math.max(wide, r.right); } if (low > foot || wide > side) document.title += ` | ${s.id} ${Math.round(low - foot)} ${Math.round(wide - side)}`; } });</script>"""
        text = page(body, at, font)
        open(src, "w", encoding="utf8").write(text.replace("</body>", spill + "</body>"))
        run = lambda *a: subprocess.run([CHROME, "--headless=new", "--disable-gpu", f"--user-data-dir={tmp}/p", *a, "file://" + src], check=True, capture_output=True, text=True, timeout=170).stdout
        title = re.search(r"<title>(.*?)</title>", run("--dump-dom", "--virtual-time-budget=4000"))[1]
        if " | " in title:
            print("These stick out (down and to the side, in dots):" + title.split("|", 1)[1])
            if "--keep" not in sys.argv:
                sys.exit(1)
        open(src, "w", encoding="utf8").write(text)
        run("--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={new}")
        if "--keep" in sys.argv:
            open("/tmp/numeron-book.pdf", "wb").write(open(new, "rb").read())
        said = [plain(p) for p in subprocess.run(["pdftotext", new, "-"], capture_output=True, text=True, check=True).stdout.split("\f")[:-1]]
        if len(said) != PAGES or len(out) != PAGES:
            sys.exit(f"{len(said)} pages in the PDF and {len(out)} written, not {PAGES}")
        for k, (i, c, t) in enumerate(out):
            for s in re.findall(r"<(?:p|h2|h3|dd|li)(?: [^>]*)?>(.*?)</(?:p|h2|h3|dd|li)>", re.sub(r"@(\w+)@", lambda m: str(at.get(m[1], "")), curl(t)), flags=re.S):
                for part in re.split(r"(?<=[.!?]) ", re.sub("<[^>]+>", "", s)):
                    if re.search("[\u0590-\u06ff]", part) or re.match(r"page \d", part.strip()):
                        continue                # right-to-left words come out of a PDF in another order
                    if plain(part) not in said[k]:
                        sys.exit(f"Not on page {k + 1}, {i}: {part}")
        subprocess.run(["pdftoppm", "-r", "100", "-f", str(at["p1"]), "-l", str(at["p1"]), "-png", "-singlefile", new, tmp + "/edge"], check=True)
        edge = Image.open(tmp + "/edge.png").convert("L")
        if max(edge.getpixel((edge.width - 4, edge.height // 2)), edge.getpixel((edge.width // 2, edge.height - 4))) > 200:
            sys.exit("The colour does not reach the edge of the page: something sticks out")
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        w = PdfWriter(clone_from=PdfReader(new))
        w.page_layout = "/TwoPageRight"             # opens as a book: the cover, and then two pages at a time
        w.write(OUT)
        print(f"{os.path.relpath(OUT, ROOT)}: {PAGES} pages, {os.path.getsize(OUT) / 1e6:.1f} MB")
        open_book(at["p7"], tmp)


def open_book(n, tmp):
    """The picture of the open book, for the front page."""
    subprocess.run(["pdftoppm", "-r", "130", "-f", str(n), "-l", str(n + 1), "-png", OUT, tmp + "/o"], check=True)
    a, b = [Image.open(os.path.join(tmp, f)).convert("RGB").resize((700, 993), Image.LANCZOS) for f in sorted(os.listdir(tmp)) if f.startswith("o-")]
    m = Image.new("RGB", (1400, 993))
    m.paste(a, (0, 0)), m.paste(b, (700, 0))
    for x in range(-30, 30):                        # the fold
        s = m.crop((700 + x, 0, 701 + x, 993))
        m.paste(s.point(lambda v: int(v * (0.82 + 0.18 * abs(x) / 30))), (700 + x, 0))
    m.save(os.path.join(ROOT, "landing", "public", "book.webp"), quality=84)


if __name__ == "__main__":
    main()
