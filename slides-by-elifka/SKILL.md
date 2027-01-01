---
name: slides-by-elifka
description: "by elifka — Creates animated, agency-quality HTML slide decks: one-sentence message titles, very little text, infographics, device mockups, any color palette. Asks for the colors before starting and writes the deck in the language of the user's prompt. Use for presentations, slides, decks, trainings, reports or meeting presentations, and for requests like 'turn this into slides' in any language. Not for explicit PowerPoint (.pptx) requests, or for an organization that has its own slide skill."
license: MIT
---

# Slides · by elifka

Decks look as if a designer at an agency made them: large type, purposeful motion, very little text. The output is **one .html file** that opens in a browser, presents full screen, prints to PDF and can be shared as a link.

Files in this folder:

- `assets/deck-template.html`: the slide engine and pattern library (progress bar with page count, transitions, shape morphing, keyboard/click/swipe navigation, step reveals, PDF mode). It is also a 21-slide demo, one pattern per slide. **Start every deck from a copy of this file.**
- `assets/palettes.json`: ready-made palettes. `assets/palettes.png`: a preview to show the user.
- `references/patterns.md`: when to use each pattern, its HTML and its limits. Read it before writing slides.
- `scripts/palette.py`: recolors a whole deck with one command and checks readability.
- `scripts/check_deck.py`: renders every slide and checks word counts and overflow.

## Language: follow the prompt

**Write the deck in the language the user wrote their prompt in**, and talk to them in that language too, including the color question. These instructions being in English says nothing about the deck's language.

- If the source material is in another language, the prompt's language still wins: a Turkish prompt with an English report gives a Turkish deck.
- If the user names a language ("make it in German"), use that one.
- If the prompt is only a file or a link with no sentence, use the language of the conversation, then the language of the material.
- Set `<html lang="…">` to the deck's language. Number formatting and uppercase letters depend on it.
- Write numbers and percentages the way that language does (`75%` in English, `%75` in Turkish, `75 %` in French).
- Translate the small fixed texts too: step hints, "Sample data" tags, labels inside mockups.
- Check that the fonts cover the script. Space Grotesk and IBM Plex Sans cover Latin only; for other scripts change the font (see below) and for right-to-left languages add `dir="rtl"` to the text blocks.
- Keep established technical terms in English where the field uses them in English, with a short gloss if the audience may not know them. Wrap them in `<span lang="en">…</span>` when the page is in another language, so that uppercase text renders correctly.

## Colors: ask first, then start

**There is no default color. Do not outline or write slides until the colors are settled.** If the user already gave them (a hex code, a logo, a palette name, "make it green"), don't ask again. Otherwise ask this first, in the user's language, and wait for the answer:

> Which colors should the deck use?
> 1. **My own colors:** send a color code, a logo or brand guidelines.
> 2. **A ready palette:** burgundy & pink, forest & lime, ocean & peach, terracotta & rose, plum & pink, midnight & amber.
> 3. **You choose:** pick what suits the topic.

- Use a multiple-choice question tool if you have one; otherwise ask in plain text.
- If you can send images, show `assets/palettes.png` with the question.
- If the purpose, audience or length is unclear as well, ask everything in **one message**.
- "Go ahead" or "I don't mind" means "you choose".
- **"You choose" does not mean burgundy.** Pick the palette that best suits the topic and audience, and give the reason in one sentence.
- If nobody can answer (a scheduled run), choose by topic and say at delivery which palette you used and that one command changes it.

Once you know the colors:

| The user gave | Do this |
|---|---|
| "You choose" | Apply the palette that suits the topic with `--theme` |
| A palette name or a description ("something green") | `python3 scripts/palette.py deck.html --theme forest` |
| One color | `python3 scripts/palette.py deck.html --main "#0B7A75"` |
| Several colors | `--main` (dominant), `--highlight` (shines on the main color), `--background` (light ground), optionally `--panel` and `--dark` |
| A logo, screenshot or brand guide | Measure the dominant colors from the file (e.g. with Pillow), never by eye; then apply as above |
| "Always use this" | `--save mybrand` adds the palette to `palettes.json`. If the installed skill is read-only, say so and suggest keeping the color codes |

Ready palettes: `burgundy`, `forest`, `ocean`, `terracotta`, `plum`, `midnight` (`--list` shows them).

Rules:

- **Never write color codes into slides.** All colors come from the `PALETTE:START … PALETTE:END` block at the top of the file, which `palette.py` writes. That is why a finished deck can still be recolored with one command.
- **No cream or beige grounds and no gradient backgrounds.** Grounds are flat: white, the main color, or a clear light tint of it. If the user asks for cream, pass it with `--background`.
- For new visuals use the role variables: `--fg`, `--muted`, `--hot` (emphasis), `--hot-fg`, `--soft`, `--card`, `--line`, `--solid`, `--solid-fg`. They adapt to every ground. In SVG write `style="fill:var(--hot)"`.
- `palette.py` prints a contrast table. On ✗, don't use that color; suggest a darker shade. Pass `!` lines on to the user in one sentence.
- Colors that carry meaning (a red strikethrough, green/red change arrows) and the user's own images don't have to match the palette.
- If the user names a company, don't write its colors from memory: verify them at the source or ask. Don't draw another company's logo or make the deck look like its official document.

**Fonts:** to change them, update `--display`, `--sans` and the Google Fonts link together, and choose a font that covers the deck's language.

## Golden rules

1. **The title is the message.** It says everything the slide has to say in one sentence. "Q3 results" is a topic. "Sales grew 20%, driven by new customers." is a message. At most **15 words**. Covers, section dividers and closings are exempt and use a short line.
2. **Little text.** At most **40 words** per slide including the title; aim for 25. No paragraphs, no bullet lists. Body text is one short sentence at most (`.sub`). Split the slide or move the rest to speaker notes.
3. **One visual idea per slide.** Numbers become charts, processes become flows, screens go into mockups, comparisons sit side by side. Only covers, dividers, quotes and closings may be text alone.
4. **Everything moves, in a meaningful order.** Title, then visual, then emphasis. A slide finishes opening within about 2.5 seconds. Looping motion is only for decoration or a single focal point.
5. **The audience always knows where they are.** The progress bar and the page count ("03 / 12") are shown together in every deck (`data-progress="both"`, on by default). The bar is clickable and advances a little with every step. Use `"bar"` or `"count"` only if the user wants just one.
6. **Slides connect.** When two consecutive slides share a number, a shape or an idea, the transition carries it. Use `data-morph` (an element flows into its counterpart on the next slide) or the **Transformation** pattern (the shape changes within one slide). Look for these links while outlining.
7. **Never invent data.** Don't present a number the user didn't give as real. If a pattern needs sample numbers, tag the slide `<span class="tag">Sample data</span>` and say so at delivery. Leave out anything you are not sure of.
8. **No meta slides.** Skip slides about the team's own process or rituals. Use the space for background: what the topic is and why it matters to this audience.
9. **Write like a native speaker.** Sentences must not read like a translation. After each slide ask: "Would someone say this in a meeting?"
10. **Case studies say what happened next.** Don't stop at the decision: show what the company did afterwards, what came of it and where it stands today, usually as a timeline with 3–4 milestones.
    - Check every date and figure against primary or reliable sources, never a single blog. If sources conflict, note both or leave the fact out.
    - Don't claim causation. If later events had other causes too, say so.
    - Details, dates and the source list go into the speaker notes.

## Cover: a visual of its own for every deck

**The default is a visual metaphor drawn from the topic.** The ready circle cover (`cover-art`) is only for topics that give no visual idea.

1. Describe the topic as one transformation or object: "from what to what?"
   - Signal, data, measurement → scattered dots pass through a filter and become a clean wave (`cover-sig`, the first slide of the template).
   - Growth, revenue → rising bars and an arrow.
   - User journey, onboarding → a winding path with a moving dot.
   - Comparison, A/B → a split scene with two densities.
   - Ecosystem, product family → a center with satellites.
   - Pricing → stepped blocks, or a lock and a door.
2. The visual sits on the right; the title stays on the left within `max-width:1000px`. They never overlap.
3. One main element (such as the filter bar) can carry `data-morph="disc" data-morph-mode="box"`; if slide 2 is `t-brand` (`morph-bg`), it grows into that slide's ground.
4. Motion order: scattered parts, main element, result. Only one small element keeps moving.
5. At most two short labels in the visual.
6. Don't give the same person the same cover visual twice in a row.

## Trainings and concept decks

- **Background first.** Open a series with 2–4 slides on what the field is and why it matters here.
- **Show the current chapter** on the cover and the dividers.
- **Same order for every concept:** theory (classic example, founding study, schematic chart) → a real, sourced case and what happened next → the audience's own work. Never open with their own work.
- **Show where famous numbers and quotes come from:** who said it, when, with what sample.
- **Make chart units clear.** If the axis is a score or a model output, say so on the slide.
- In a non-English deck, give the English name of each concept under its title with `.en`.
- Label illustrative screens "Illustrative screen" and hypothetical situations "Scenario", in the deck's language.

## Workflow

### 1. Clarify

Find out, unless the message already says so: the **purpose**, the **audience**, the **colors** (never start without them), the rough **length**, and any **data, screenshots or images**.

If the user gave raw material (notes, a document, an old deck), infer purpose, audience and length from it and ask only about the one thing that is unclear. **The color question is the exception:** ask it even then.

### 2. Outline the titles

List all titles in order, each with its pattern and its link to the previous slide. **Test:** reading the titles alone must tell the whole story. Show the list to the user; for a short, clear request, show it and carry on without waiting.

| Type | Flow |
|---|---|
| **Onboarding / story** | Cover → who we are and why → before/now → how we work (cycle/ecosystem) → examples (mockup, number) → principle → closing |
| **Report** | Cover → main result (big number) → 3–5 findings (a chart each) → why (funnel/comparison) → next steps (timeline/cards) → closing |
| **Decision / proposal** | Cover → problem → options (comparison) → recommendation → plan (timeline) → what is needed → closing |
| **Training / how-to** | Cover → agenda → per rule: divider + example (✕/✓, mockup) → summary cards → closing |
| **Concept lesson** | Cover → background → per concept: divider → theory → case → what happened next → our work → questions → closing |

### 3. Choose a pattern for each slide

Read `references/patterns.md`.

| Content | Pattern |
|---|---|
| One striking number | Big number |
| Difference between categories | Horizontal bars |
| Change over time | Columns |
| Share / percentage | Ring |
| Loss by stage | Funnel |
| Repeating process | Cycle |
| Center + parts | Ecosystem |
| Before / after | Before → Now |
| Right / wrong, A / B | Comparison |
| Dates, roadmap, what happened next | Timeline |
| 2–4 equal ideas | Cards |
| App screen | Phone mockup |
| Web page, dashboard | Browser mockup |
| Real photo | Full-screen photo |
| Three parts told in order | Step by step (`data-steps`) |
| Dialogue | Speech bubbles |
| One structure becoming another | Transformation (`data-steps` + `step-1`) |
| An element that continues | `data-morph` |
| Customer voice, principle | Quote |
| New section | Section divider |
| Theory, curve, schematic | Inline SVG (right side of `.split-4060`) |

Don't repeat a pattern back to back. Build rhythm with the themes, never more than two of the same in a row:

- `t-light`: **slides with more content, data or text.** The easiest to read.
- `t-brand`: covers, dividers, big numbers, closings; few words, strong effect.
- `t-sand`: breaks the rhythm; at most a quarter of the deck.

### 4. Write the deck

1. Copy `assets/deck-template.html` to the working folder. Use an ASCII file name.
2. Set `lang`, `<title>` and the footer in `<main id="stage" data-foot="…" data-progress="both">` (e.g. `Company · Deck name`). Don't carry the template's "by elifka" signature into the user's deck. Apply the chosen palette with `palette.py` now. The template shows burgundy as an example but is marked "palette not chosen": run `--theme burgundy` even if the user picked burgundy, or `check_deck.py` will fail.
3. Delete the demo slides (the first to the last `<section>` in `<main>`). **Keep the stage frame (`<div class="chrome">`, `.debug-badge`)**; the engine needs it. Copy the patterns you need and change their content. **Don't touch the engine's CSS or JS.** Put new classes at the end of the pattern CSS, using role variables only.
4. Give every slide a `kicker` with a section number and a short name (`02 — Data`).
5. Long explanations and sources go into the slide as `<!-- Speaker note: … -->`.
6. Read all the text once more only for how naturally it flows.

**Images:** embed everything the user provides as base64 so the deck stays one file. Put screenshots inside a phone or browser mockup, never bare. Without a screenshot, build a simple interface from the `.ui-*` parts. Don't draw other brands' logos or recognizable characters.

### 5. Check (don't skip)

```bash
python3 <skill-folder>/scripts/check_deck.py deck.html
```

It reports words (max 40), title length (max 15), overflow, JS errors and a missing palette, and writes a contact sheet, `all-slides.png`. "deck is not defined" means the stage frame was deleted.

- Fix every ✗ and run it again.
- **Look at the contact sheet** and at any suspicious slide in full size. The script can't see overlapping elements, clipped SVG labels, poor contrast, uneven space or a single word left on its own line.
- Without Playwright: `pip install playwright --break-system-packages && python3 -m playwright install chromium`. If that is impossible, tell the user to open the deck and press `D` on each slide.

### 6. Deliver

- Send the `.html` file. If the user wants a link, publish it as an artifact too.
- Keep the message short: number of slides, which slides carry "Sample data", "Scenario" or "Illustrative" tags, where the speaker notes are, the sources, and the shortcuts below.

## While presenting (pass on to the user)

- **→ / space / click:** next. **←:** back. **F:** full screen.
- **Click the progress bar:** jumps to that point.
- **#7** at the end of the address opens slide 7.
- **PDF:** open `deck.html?static`, then Print → Save as PDF.
- **D:** word and overflow check while preparing.

## Design principles

- **One focus.** One place per slide draws the eye first, in `--hot`.
- **Hierarchy.** Title > visual > one line of text > label. Text below the title is less than half its size.
- **Alignment.** Everything aligns to the left margin (150px) or the exact center.
- **Space.** About a third of a slide may stay empty. If it doesn't fit, split it; don't shrink it.
- **Consistency.** The same kind of information always uses the same pattern, and the fonts stay the same throughout.

## Final checklist

- [ ] The deck is in the language of the prompt, `lang` is set, and no template text is left untranslated.
- [ ] Colors were asked for or given; no ✗ from `palette.py`; no color codes in slides.
- [ ] The titles alone tell the story; each is one sentence of at most 15 words.
- [ ] No slide exceeds 40 words; no bullet lists.
- [ ] Every content slide has a visual.
- [ ] The text sounds native.
- [ ] No invented data; samples and scenarios are tagged.
- [ ] Cases say what happened next, with sources in the notes.
- [ ] Consecutive slides that share something are linked; themes alternate.
- [ ] The cover visual comes from the topic and doesn't touch the title.
- [ ] Images are embedded.
- [ ] `check_deck.py` passes and you have looked at the contact sheet.
