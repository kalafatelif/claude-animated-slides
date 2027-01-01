#!/usr/bin/env python3
"""
Palette tool: changes all the colors of a deck in one place.

    python3 palette.py --list                              show the ready palettes
    python3 palette.py deck.html --theme forest            apply a ready palette
    python3 palette.py deck.html --main "#0B7A75"          build a palette from one brand color
    python3 palette.py deck.html --main "#0B7A75" --highlight "#FFD166" --background "#F2F7F6"
    python3 palette.py --main "#0B7A75" --save mybrand     add the palette to assets/palettes.json

Only --main is required; the rest is derived from it. The main color is never altered.
Readability (WCAG contrast) is adjusted automatically and printed.
Standard library only.
"""
import argparse, colorsys, json, pathlib, re, sys

STORE = pathlib.Path(__file__).resolve().parent.parent / "assets" / "palettes.json"
BLOCK = re.compile(r"(/\* PALETTE:START[^\n]*\*/\n).*?(\n/\* PALETTE:END \*/)", re.S)
KEYS = ["main", "highlight", "background", "panel", "dark", "soft", "mid", "accent"]


def parse(s):
    s = s.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", s):
        sys.exit(f"Invalid color: #{s} (example: #8C1D40)")
    return "#" + s.upper()


def rgb(h):
    return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]


def to_hex(c):
    return "#" + "".join(f"{round(max(0, min(1, x)) * 255):02X}" for x in c)


def hsl(hue, sat, light):
    return to_hex(colorsys.hls_to_rgb(hue, light, sat))


def luminance(h):
    r, g, b = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in rgb(h)]
    return .2126 * r + .7152 * g + .0722 * b


def contrast(a, b):
    a, b = sorted((luminance(a), luminance(b)), reverse=True)
    return (a + .05) / (b + .05)


def mix(a, b, t):
    return to_hex([x * (1 - t) + y * t for x, y in zip(rgb(a), rgb(b))])


def readable_on(ground, dark):
    """White if it reads well on the ground, otherwise the better of white and dark."""
    if contrast("#FFFFFF", ground) >= 4.5:
        return "#FFFFFF"
    return max(("#FFFFFF", dark), key=lambda c: contrast(c, ground))


def build(p):
    main = parse(p["main"])
    h, l, s = colorsys.rgb_to_hls(*rgb(main))
    gray = s <= .08
    dark = parse(p.get("dark") or hsl(h, min(s, .5), .11))
    paper = parse(p.get("background") or "#FFFFFF")
    panel = parse(p.get("panel") or hsl(h, s if gray else min(max(s, .35), .7), .87))
    soft = parse(p.get("soft") or hsl(h, min(s, .55), .89))
    mid = parse(p.get("mid") or hsl(h, min(s, .5), min(.82, l + .18)))
    surface = mix(paper, "#FFFFFF", .75)
    wash = mix(paper, dark, .05)

    on_main = readable_on(main, dark)
    wanted = parse(p.get("highlight") or hsl(h, s if gray else min(max(s, .6), .95), .88))
    glow, notes = wanted, []
    if contrast(glow, main) < 3:
        glow = "#FFFFFF" if on_main != "#FFFFFF" and contrast("#FFFFFF", main) >= 3 else on_main
        if p.get("highlight"):
            notes.append(f"highlight {wanted} is not readable on the main color; using {glow}.")
    accent = first = parse(p.get("accent") or main)
    for _ in range(60):
        if min(contrast(accent, paper), contrast(accent, panel)) >= 4.5:
            break
        accent = mix(accent, dark, .06)
    if accent != first:
        notes.append(f"{first} is hard to read as text on light grounds; using the darker {accent} there.")
    mark = f"color-mix(in srgb,{glow} 42%,transparent)" if on_main == "#FFFFFF" else "rgba(255,255,255,.6)"

    roles = {
        "brand": main, "on-brand": on_main, "glow": glow, "on-glow": readable_on(glow, dark), "mark": mark,
        "accent": accent, "on-accent": readable_on(accent, dark), "ink": dark, "paper": paper, "sand": panel,
        "surface": surface, "wash": wash, "tint": soft, "mid": mid,
    }
    tests = [("text on main", on_main, main, 4.5), ("highlight on main", glow, main, 3),
             ("text on light", dark, paper, 4.5), ("accent on light", accent, paper, 4.5),
             ("text on panel", dark, panel, 4.5), ("accent on panel", accent, panel, 4.5),
             ("text on muted fill", dark, soft, 4.5)]
    return roles, [(n, contrast(a, b), low) for n, a, b, low in tests], notes


def css(roles):
    about = {"brand": "main ground", "on-brand": "text on main", "glow": "highlight on main", "on-glow": "text on highlight",
             "mark": "marker line on main", "accent": "emphasis on light grounds", "on-accent": "text on accent",
             "ink": "dark text and boxes", "paper": "light ground", "sand": "tinted ground", "surface": "card",
             "wash": "light fill inside cards", "tint": "muted fill, marker line", "mid": "midtone"}
    return ":root{\n" + "\n".join(f"  --{k}:{v}; /* {about[k]} */" for k, v in roles.items()) + "\n}"


def main():
    ap = argparse.ArgumentParser(description="Change the palette of a deck.")
    ap.add_argument("html", nargs="?")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--theme")
    ap.add_argument("--save", metavar="NAME")
    for k in KEYS:
        ap.add_argument("--" + k, metavar="#HEX")
    a = ap.parse_args()
    store = json.loads(STORE.read_text(encoding="utf8"))

    if a.list:
        for k, v in store.items():
            print(f"{k:<12} {v.get('name', k):<20} main {v['main']}  highlight {v.get('highlight', '-')}")
        return
    chosen = {}
    if a.theme:
        if a.theme not in store:
            sys.exit(f"No palette '{a.theme}'. Available: {', '.join(store)}")
        chosen = dict(store[a.theme])
    chosen.update({k: getattr(a, k) for k in KEYS if getattr(a, k)})
    if "main" not in chosen:
        sys.exit('Give --theme or --main. Example: palette.py deck.html --main "#0B7A75"')

    roles, tests, notes = build(chosen)
    if a.html:
        f = pathlib.Path(a.html)
        new, n = BLOCK.subn(lambda m: m.group(1) + css(roles) + m.group(2), f.read_text(encoding="utf8"))
        if n != 1:
            sys.exit("PALETTE:START / PALETTE:END not found; this file was not made from the template.")
        f.write_text(new, encoding="utf8")
        print(f"✓ {f.name} updated")
    else:
        print(css(roles))
    for name, c, low in tests:
        print(f" {'✓' if c >= low else '✗'} {name:<20} {c:4.1f}:1 (min {low})")
    for n in notes:
        print(" !", n)
    if a.save:
        store[a.save] = {"name": a.save, **{k: chosen[k] for k in KEYS if k in chosen}}
        STORE.write_text("{\n" + ",\n".join(f"  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}" for k, v in store.items()) + "\n}\n", encoding="utf8")
        print(f"✓ saved as '{a.save}'")
    if any(c < low for _, c, low in tests):
        sys.exit(1)


if __name__ == "__main__":
    main()
