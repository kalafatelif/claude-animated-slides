#!/usr/bin/env python3
"""
Deck check: renders every slide at 1920x1080 in its final state, takes screenshots
and reports broken rules (word count, title length, overflow, missing palette).

Usage:
    python3 check_deck.py deck.html [--out folder]

Needs playwright (python) + chromium. If missing:
    pip install playwright --break-system-packages && python3 -m playwright install chromium

Without access to Google Fonts it tries npm (@fontsource); failing that it renders
with a system font and says so (the layout is still checked).
"""
import argparse, json, os, pathlib, shutil, subprocess, sys, tempfile

FONTS = {
    "Space Grotesk": ("space-grotesk", [400, 500, 600, 700]),
    "IBM Plex Sans": ("ibm-plex-sans", [400, 500, 600]),
}
LIMIT_WORDS, LIMIT_TITLE = 40, 15


def fetch_fonts(cache: pathlib.Path):
    """Download the @fontsource packages from npm; None if that fails."""
    if (cache / "ok").exists():
        return cache
    if not shutil.which("npm"):
        return None
    cache.mkdir(parents=True, exist_ok=True)
    try:
        for _, (slug, _) in FONTS.items():
            subprocess.run(["npm", "pack", f"@fontsource/{slug}"], cwd=cache, check=True,
                           capture_output=True, timeout=120)
            tgz = next(cache.glob(f"fontsource-{slug}-*.tgz"))
            d = cache / slug
            d.mkdir(exist_ok=True)
            subprocess.run(["tar", "xzf", str(tgz), "-C", str(d), "--strip-components=1"], check=True)
        (cache / "ok").write_text("1")
        return cache
    except Exception as e:  # noqa
        print("! Could not download the fonts, using a system font:", e)
        return None


def font_css(cache):
    css = []
    for fam, (slug, weights) in FONTS.items():
        for w in weights:
            for sub, rng in (("latin", "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"),
                             ("latin-ext", "U+0100-02AF,U+0304,U+0308,U+0329,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF")):
                f = cache / slug / "files" / f"{slug}-{sub}-{w}-normal.woff2"
                if f.exists():
                    css.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;"
                               f"src:url('https://fonts.gstatic.com/local/{f.name}') format('woff2');unicode-range:{rng}}}")
    return "\n".join(css)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    src = pathlib.Path(a.html).resolve()
    out = pathlib.Path(a.out or (src.parent / (src.stem + "_check"))).resolve()
    out.mkdir(parents=True, exist_ok=True)

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.exit("playwright is missing: pip install playwright --break-system-packages && python3 -m playwright install chromium")

    cache = fetch_fonts(pathlib.Path(tempfile.gettempdir()) / "deck-fonts")
    css = font_css(cache) if cache else ""

    report = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1920, "height": 1080})
        if css:
            pg.route("https://fonts.googleapis.com/**", lambda r: r.fulfill(status=200, content_type="text/css", body=css))
            def serve(route):
                name = route.request.url.rsplit("/", 1)[-1]
                for slug in ("space-grotesk", "ibm-plex-sans"):
                    f = cache / slug / "files" / name
                    if f.exists():
                        return route.fulfill(status=200, content_type="font/woff2", body=f.read_bytes())
                route.abort()
            pg.route("https://fonts.gstatic.com/**", serve)
        else:
            pg.route("https://fonts.googleapis.com/**", lambda r: r.abort())
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(src.as_uri() + "?static", wait_until="load")
        pg.evaluate("document.fonts.ready")
        n = pg.evaluate("deck.count")
        for i in range(n):
            pg.evaluate(f"deck.go({i},{{force:true}})")
            pg.wait_for_timeout(250)
            st = pg.evaluate("deck.current()")
            shot = out / f"slide-{i+1:02d}.png"
            pg.screenshot(path=str(shot))
            st["png"] = str(shot)
            report.append(st)
        b.close()

    bad = 0
    unset = "PALETTE:NOT-CHOSEN" in src.read_text(encoding="utf8")
    print(f"\n{src.name}: {n} slides\n")
    for s in report:
        issues = []
        if s["words"] > LIMIT_WORDS: issues.append(f"{s['words']} words (> {LIMIT_WORDS})")
        if s["titleWords"] > LIMIT_TITLE: issues.append(f"title {s['titleWords']} words (> {LIMIT_TITLE})")
        if s["overflow"]: issues.append(f"{s['overflow']} overflowing: {s['overText']}")
        bad += bool(issues)
        mark = "✗" if issues else "✓"
        print(f" {mark} {s['i']:02d} {s['label'][:22]:<22} {s['words']:>3} words · title {s['titleWords']:>2}  {'; '.join(issues)}")
    if errors:
        print("\nJS errors:", *errors, sep="\n  ")
    if unset:
        print("\n✗ No palette chosen: ask the user for the colors, then apply them with palette.py.")
    print(f"\n{'Palette missing' if unset and not bad and not errors else 'No problems' if not bad and not errors else str(bad)+' slides with problems'} · images: {out}")
    if not css:
        print("! Fonts did not load; line breaks may differ slightly in the real deck.")

    # contact sheet
    try:
        from PIL import Image
        thumbs = [Image.open(s["png"]).resize((480, 270)) for s in report]
        cols = 4
        rows = (len(thumbs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * 490 + 10, rows * 280 + 10), (38, 34, 36))
        for k, t in enumerate(thumbs):
            sheet.paste(t, (10 + (k % cols) * 490, 10 + (k // cols) * 280))
        sheet.save(out / "all-slides.png")
        print("Contact sheet:", out / "all-slides.png")
    except Exception:
        pass
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1))
    sys.exit(1 if bad or errors or unset else 0)


if __name__ == "__main__":
    main()
