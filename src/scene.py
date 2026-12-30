"""Draws the view from the cafe window: Waltham Common, looking south from Main Street."""
import math, random

def tree(seed, h, depth=8, spread=0.42):
    """One bare tree as a few stroked paths, plus the leaf clusters at its branch tips."""
    r = random.Random(seed)
    levels = {}
    tips = []
    def grow(x, y, a, l, d):
        x2, y2 = x + math.cos(a) * l, y - math.sin(a) * l
        levels.setdefault(d, []).append(f"M{x:.0f} {y:.0f}L{x2:.0f} {y2:.0f}")
        if d <= 3:
            tips.append((x2, y2))
        if d == 0:
            return
        n = 3 if d == depth - 1 else 2
        for i in range(n):
            t = (i - (n - 1) / 2) * spread * (1.5 if n == 2 else 1.25)
            grow(x2, y2, a + t + r.uniform(-.16, .16), l * r.uniform(.70, .86), d - 1)
    grow(0, 0, math.pi / 2 + r.uniform(-.05, .05), h * .235, depth - 1)
    wood = "".join(
        f'<path d="{"".join(v)}" stroke-width="{max(1.1, h * .034 * (.66 ** (depth - 1 - d))):.1f}"/>'
        for d, v in sorted(levels.items(), reverse=True))
    r.shuffle(tips)
    back, front = [], []
    for i, (x, y) in enumerate(tips[:64]):
        rad = h * r.uniform(.05, .095)
        c = f"M{x-rad:.0f} {y:.0f}a{rad:.0f} {rad:.0f} 0 1 0 {2*rad:.0f} 0a{rad:.0f} {rad:.0f} 0 1 0 {-2*rad:.0f} 0"
        (back if i % 3 else front).append(c)
    return (f'<g class="wood">{wood}</g>'
            f'<path class="leaf-b" d="{"".join(back)}"/><path class="leaf-f" d="{"".join(front)}"/>')

def lamp(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path class="iron" d="M-2 0h4v-92h-4zM-7 0h14v-7h-14zM-5 -92h10l3 -4h-16z"/>'
            f'<circle class="globe" cy="-107" r="11"/><circle class="glow" cy="-107" r="46"/></g>')

def city_hall():
    w = []
    for i in range(7):
        x = 24 + i * 41
        w.append(f'<path class="win" d="M{x} -142h17v38h-17zM{x} -84h17v44h-17z"/>')
        w.append(f'<path class="stone-d" d="M{x-15} -150h6v116h-6z"/>')
    return ('<g transform="translate(150 432)">'
            '<path class="stone" d="M0 0v-160h300v160z"/><path class="stone-l" d="M-6 -160h312v-10h-312zM-3 -34h306v6h-306z"/>'
            '<path class="stone-l" d="M88 -170l62 -36l62 36z"/><circle class="win" cx="150" cy="-184" r="8"/>'
            + "".join(w) +
            '<path class="stone-l" d="M104 0h92v-6h-92zM110 -6h80v-6h-80zM116 -12h68v-6h-68zM122 -18h56v-6h-56z"/>'
            '<path class="door" d="M128 -24v-30h12v30zM144 -24v-30h12v30zM160 -24v-30h12v30z"/></g>')

def bandstand():
    posts = "".join(f'<path class="paint" d="M{x} -20h5v-66h-5z"/>' for x in (-70, -42, -14, 9, 37, 65))
    rail = "".join(f"M{x} -22v-20" for x in range(-66, 70, 7))
    return ('<g transform="translate(805 452)">'
            '<path class="stone-d" d="M-80 0h160v-20h-160z"/><path class="paint" d="M-84 -20h168v-5h-168z"/>'
            f'{posts}<path class="rail" d="{rail}M-68 -42h136"/>'
            '<path class="paint" d="M-84 -86h168v-7h-168z"/><path class="roof" d="M-92 -93h184l-70 -46h-44z"/>'
            '<path class="roof-l" d="M-22 -139h44l-14 -16h-16z"/><path class="paint" d="M-1.5 -155h3v-16h-3z"/>'
            '<path class="stone-d" d="M-22 0h44v5h-44zM-28 5h56v5h-56z"/></g>')

def monument():
    return ('<g transform="translate(1180 470)"><path class="stone-d" d="M-30 0h60v-12h-60z"/><path class="stone" d="M-22 -12h44v-34h-44z"/>'
            '<path class="stone-l" d="M-25 -46h50v-6h-50z"/><path class="stone" d="M-13 -52h26l-7 -86h-12z"/><path class="stone-l" d="M-6 -138h12l-6 -10z"/></g>')

def scene():
    big = [(tree(7, 430), 520, 520, 1.0), (tree(21, 470), 1390, 548, 1.0), (tree(4, 400), 40, 540, 1.0)]
    mid = [(tree(12, 260, 7), 655, 446), (tree(33, 280, 7), 975, 448), (tree(18, 250, 7), 1090, 442), (tree(27, 270, 7), 1262, 450), (tree(40, 240, 7), 1560, 448)]
    far = "M0 418" + "".join(f"q{20+((i*37)%17)} -{24+((i*53)%26)} {40+((i*37)%17)*1} 0" for i in range(38)) + "V440H0z"
    clouds = ('<g class="clouds"><path d="M250 112q12 -34 52 -28q22 -34 66 -16q40 -12 52 22q34 0 34 22z"/>'
              '<path d="M900 72q10 -24 38 -20q18 -26 52 -12q30 -8 40 16q26 0 26 16z"/>'
              '<path d="M1270 150q12 -28 44 -24q20 -28 56 -12q36 -10 46 18q28 2 28 18z"/></g>')
    out = ['<svg class="scene" viewBox="0 0 1600 620" preserveAspectRatio="xMidYMax slice" role="img" '
           'aria-label="Illustration of Waltham Common through the cafe window: City Hall on the left, the bandstand in the middle, trees, paths and a monument.">',
           '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="sky-a"/><stop offset=".72" class="sky-b"/></linearGradient>'
           '<radialGradient id="halo"><stop offset="0" stop-color="#fff3c4" stop-opacity=".85"/><stop offset="1" stop-color="#fff3c4" stop-opacity="0"/></radialGradient></defs>',
           '<rect width="1600" height="620" fill="url(#sky)"/>',
           '<g class="stars">' + "".join(f'<circle cx="{(i*263)%1600}" cy="{(i*97)%300}" r="{1+(i%3)*.5}"/>' for i in range(46)) + '</g>',
           '<g class="sun"><circle r="120" fill="url(#halo)"/><circle r="30" class="disc"/></g>', clouds,
           f'<path class="far" d="{far}"/>', city_hall(),
           '<path class="lawn" d="M0 428Q800 414 1600 430V620H0z"/><path class="lawn-l" d="M0 474Q500 452 900 470T1600 470V620H0z"/>',
           '<path class="path" d="M770 462h70Q850 520 1010 560H590Q750 520 770 462z"/>',
           '<path class="path" d="M860 458Q1080 470 1600 512v18Q1100 486 850 468zM760 458Q520 470 0 508v18Q500 484 770 468z"/>']
    for t, x, y in mid:
        out.append(f'<g class="tree" transform="translate({x} {y})">{t}</g>')
    out += [monument(), bandstand(), lamp(700, 500, .95), lamp(925, 502, .95)]
    for t, x, y, s in big:
        out.append(f'<g class="tree big" transform="translate({x} {y}) scale({s})">{t}</g>')
    out += ['<path class="dusk" d="M0 0h1600v620H0z"/>',
            '<path class="walk" d="M0 560h1600v26H0z"/><path class="curb" d="M0 586h1600v7H0z"/><path class="road" d="M0 593h1600v27H0z"/>',
            '<g class="night">' + "".join(f'<path d="M{174+i*41} 290h17v38h-17zM{174+i*41} 348h17v44h-17z"/>' for i in (0, 2, 3, 6))
            + '<circle cx="700" cy="398" r="10"/><circle cx="700" cy="398" r="60" fill="url(#halo)"/><circle cx="925" cy="400" r="10"/><circle cx="925" cy="400" r="60" fill="url(#halo)"/></g>',
            '</svg>']
    return "".join(out)
