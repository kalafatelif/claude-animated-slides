# Pattern library

Every pattern works in `assets/deck-template.html`. Copy its `<section>` and change the content. Write all visible text in the deck's language.

## Common structure

```html
<section class="slide t-brand" data-label="Short name">
  <div class="kicker"><span class="n">02</span><span class="rule"></span>Section name</div>
  <h2 class="title"><span class="mask"><span class="rise">The whole message in one sentence.</span></span></h2>
  <p class="sub fx mt-m" style="--d:.7s">One optional short sentence.</p>
  <!-- visual -->
</section>
```

**Themes.** `t-light` (data and content), `t-brand` (the main color: cover, big number, closing), `t-sand` (tinted ground, sparingly).

**Colors.** Patterns contain no fixed colors. "Emphasis color" below means `--hot`, "muted fill" means `--soft`.

**Title sizes.** `.title` for content (74px), `.title-l` for dividers and photos (104px), `.title-xl` for cover and closing (150px).

**Emphasis.** `<span class="y">word</span>` colors a word; `<span class="hl">word</span>` underlines it like a marker. One per slide.

**Motion classes.**

| Class | Effect |
|---|---|
| `.mask>.rise` | A title line slides up from behind a mask. One `.mask` per line; delay with `--d`. |
| `.fx` / `.fx-l` / `.fx-s` | Appears from below / from the left / by springing up in size. |
| `.pop` | Bounces in. |
| `.stagger` | Children arrive in turn. `--base` start, `--gap` interval. |
| `.svg-pop` | An SVG element grows from its center. |
| `.draw` | An SVG line draws itself. Needs `pathLength="1"`. |
| `.spin` | Rotates. `--o` origin, `--dur` duration. |
| `.bob` / `.flow` / `.ping` | Floats / dashed line flows / pulse ring. |

**Delay.** `style="--d:.4s"`. Order: title (0–0.4s), visual (0.4–1.2s), emphasis and labels (1.2–2s).

**Counting numbers.** `<span data-count="42.5" data-decimals="1" data-prefix="$" data-suffix="K">$42.5K</span>` counts up from 0 in the format of the page's `lang`. Write the final value inside the tag; PDF mode shows it. Put the percent sign where the language puts it: `data-suffix="%"` or `data-prefix="%"`.

**Step reveals.** Add `data-steps="3"` to the slide and `class="step" data-step="1"` to the elements. Each → opens the next one. Optional hint: `<div class="step-hint">→ reveal</div>`.

---

## Topic cover (`cover-sig` and variants)

**When:** the default cover.

The ready example turns noise into signal: 30–35 scattered dots (`.pop` + `.bob`), five thin lines (`.draw`) gathering at a filter bar (`.fx-s`, `data-morph="disc"`), then a clean sine wave (`.draw`) with a small moving dot. Two labels below.

Coordinates in the 900×700 SVG: dots x 20–360, y 120–580; filter x 420, y 110, 44×480, rx 22; wave x 470–890, center y 350, amplitude 95, 2.25 periods.

**Your own variant:** keep the frame (`.art` + 900×700 SVG on the right, clear of the title) and change the parts to fit the topic: a path, steps, a split scene, an orbit.

## Spare cover (`cover-art`)

**When:** the topic gives no visual metaphor. **Limits:** two short title lines, one sentence of up to 15 words, date and team.

## Agenda (`.agenda`)

**When:** more than three sections, or a training. **Limits:** 2–6 items of up to 5 words.

```html
<div class="agenda stagger"><div class="it"><span class="num">01</span><span class="txt">Short item</span></div>…</div>
```

## Section divider (`.section-wrap`)

**When:** decks over 12 slides. **Limits:** a giant number and a name of up to 4 words, nothing else. Usually `t-brand` or `t-sand`. For a term in a second language add `<div class="en" lang="en">` under the name.

## Comparison ✕ / ✓ (`.vs`)

**When:** wrong/right, old/new, A/B. **Limits:** a label and up to 12 words per card.

The left card is `.vs-bad` (faded; `.strike` crosses the text out), the right card `.vs-good` (solid, with a shadow in the emphasis color). The winner is always on the right.

## Big number (`.bignum`)

**When:** the single most striking figure. **Limits:** up to 4 characters; units in `<small>`. Use `.split-4060`: number left, title right.

## Horizontal bars (`.bars`)

**When:** comparing 3–6 categories. **Limits:** labels of up to 2 words, the value inside the bar. Sort from largest to smallest; `--v` is 0–100 relative to the largest. One row gets `.hot`.

```html
<div class="bars">
  <div class="bar-row hot" style="--i:0"><span class="bl">Label</span><div class="bar-track"><div class="bar-fill" style="--v:100"><span>42K</span></div></div></div>
</div>
```

## Columns (`.cols`)

**When:** change over time, 3–8 columns. **Limits:** value above, short label below. The last or key column gets `.hot`.

```html
<div class="cols">
  <div class="col" style="--i:0"><span class="cv">12</span><div class="cb" style="--v:40"></div></div>
  <div class="col hot" style="--i:3"><span class="cv">30</span><div class="cb" style="--v:100"></div></div>
</div>
<div class="col-labels"><span>Q1</span>…<span>Q4</span></div>
```

## Ring (`.donut`)

**When:** one share or percentage. Never several slices. `--v` takes the same value on `.donut` and on the `.val` circle.

## Funnel (`.funnel`)

**When:** loss across stages. **Limits:** 3–6 stages with names of up to 2 words. `--w` is proportional but not below 30, or the text won't fit. `.drop` holds the loss; the largest one gets `.hot` and `<span class="tag solid">`.

## Cycle (`.cycle` SVG)

**When:** repeating processes. **Limits:** 5 nodes, one word of up to 9 letters each. Nodes light up in turn. Center 380,380, radius 270, angle `-90 + i·360/n` degrees.

## Ecosystem (`.orbit` SVG)

**When:** a center with teams or parts around it. **Limits:** 4–7 satellites of one word (up to 10 letters), up to 8 letters in the center. Center 380,380, radius 250, same angle formula. A `line.flow` connects each satellite.

## Before → Now (`.ba`)

**When:** a change in how things work. **Limits:** 3–5 chips per row, up to 2 words each. The old row is faded with arrows; the new row is solid inside one dashed frame.

## Timeline (`.tl`)

**When:** roadmaps, milestones, what happened next. **Limits:** 3–5 steps (`--n`), a date and up to 3 words each. The current step gets `.now`.

## Phone mockup (`.phone`)

**When:** showing an app screen. **Limits:** up to 2 callouts of up to 3 words.

- **With a screenshot:** put `<img src="data:image/png;base64,…">` inside `.screen`.
- **Without one:** build the screen from `.ui-sm`, `.ui-h`, `.ui-card`, `.ui-bar`, `.ui-grid`, `.ui-btn`.

Callouts are positioned absolutely inside `.mock-wrap`; set `top`/`bottom` to match what they point at, and the direction with `flex-direction:row-reverse` and `--from:right`. If a callout hits the title, align the phone left and put the callouts on its right.

## Browser mockup (`.browser`)

**When:** web pages, dashboards, reports. **Limits:** up to 3 KPI boxes and 1 chart. The key KPI gets `.focus`. Put a real screenshot inside `.body`; a `.ping` ring can mark the important spot.

## Cards (`.cards`)

**When:** 2–4 ideas of equal weight. **Limits:** an icon, a title of up to 3 words and one sentence of up to 8 words. `--n` is the number of cards. Icons are inline 24×24 SVG strokes without fill.

## Step by step (`.steps3` + `data-steps`)

**When:** problem → idea → result. **Limits:** 3 columns with a label and up to 5 words.

## Speech bubbles (`.chat`)

**When:** a dialogue, or how a decision came about. **Limits:** 3–5 bubbles, a speaker tag and up to 7 words each.

```html
<div class="chat">
  <div class="msg" style="--i:0"><span class="who-tag">Marketing</span><p>Short sentence.</p></div>
  <div class="msg right" style="--i:1"><span class="who-tag">Design</span><p>Short sentence.</p></div>
  <div class="msg right hot" style="--i:3"><span class="who-tag">Analytics</span><p>The conclusion.</p></div>
</div>
```

Speakers alternate sides with `.right`. Only the concluding bubble gets `.hot`. Works best on `t-light` or `t-sand`.

## Transformation (`data-steps="1"` + `.step-1`)

**When:** one structure becomes another: silos → shared table, scattered → ordered. **Limits:** 4–7 elements and two one-line titles (before and after) of up to 7 words.

On → the engine adds `step-1` to the slide. CSS transitions move each element from `--x0/--y0` to `--x1/--y1`, the silos collapse, the table and its core appear and the title changes from `.st-a` to `.st-b`.

- Silos: `x = 70 + i·252` for 6 elements; people start in the middle of their silo at `y = 330`.
- Table: center 800,320, `rx = 440`, `ry = 215`. End position: `x1 = 800 + 440·cos(θ)`, `y1 = 320 + 215·sin(θ)`.
- Angles for 6 elements, left to right: −150, 150, −90, 90, −30, 30 degrees, so that the paths don't cross.

Other transformations work the same way: start and end positions as CSS variables, and a `.slide.step-1 .element{…}` rule for the end state.

## Morph between slides (`data-morph`)

**When:** an element continues on the next slide. Give both elements the same value.

```html
<!-- slide A --> <circle data-morph="disc" data-morph-mode="box" …/>
<!-- slide B --> <div class="art morph-bg" data-morph="disc" data-morph-mode="box"></div>
```

- **`data-morph-mode="box"`:** a colored shape changes position, size, corners and color (circle → full screen, card → panel). SVG elements always use this mode. For a full-screen ground use `<div class="art morph-bg">` in the next slide's color.
- **No mode:** the element itself (number, word, icon) scales and moves to its new place.

Rules: stay within one color family; no entrance class (`fx`, `pop`…) on the target; at most 2 elements per transition. Morphing is off in static/PDF mode.

## Quote (`.quote`)

**When:** a customer's voice or a principle. **Limits:** up to 20 words. Always name the source; if the quote isn't real, label it "principle" or "example".

## Full-screen photo (`.photo-bg`)

**When:** people, places, products, an emotional opening. **Limits:** up to 10 words in `.title-l` on the left.

```html
<section class="slide t-brand">
  <div class="photo-bg"><img src="data:image/jpeg;base64,…" alt=""></div>
  <h2 class="title-l" style="max-width:1000px"><span class="mask"><span class="rise">Sentence.</span></span></h2>
</section>
```

## Closing (`.closing`)

**When:** always the last slide. **Limits:** 1–3 short lines with the main message, then thanks or contact details.

---

## Writing a new pattern

- The stage is 1920×1080, in px. Content stays within 150px side margins, 150px top and 130px bottom. Decoration may bleed off the edges, but keep the bottom 110px clear: the footer and page count sit there.
- Use role variables only (`--fg`, `--hot`, `--soft`, `--card`, `--line`, `--solid`…).
- Tie entrance motion to `.slide.active` and end it with `forwards`, so that PDF mode shows the final state.
- Add the CSS to the pattern section and run `check_deck.py`.
