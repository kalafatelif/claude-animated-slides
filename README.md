# Slides · by elifka

A Claude skill for slide decks that look designed: very little text, purposeful motion, and your own colors. Give Claude your notes, in your own language, and get slides people actually want to look at.

![Animated example](docs/images/demo.gif)

## What it does

- **Titles that say the message.** Not "Third-quarter sales" but "Sales grew 20%, driven by new customers."
- **40 words per slide at most.** You tell the rest; details go to the speaker notes.
- **Numbers become charts, processes become flows, screens go into device frames.** More than 20 ready patterns.
- **Slides flow into each other.** A shape on the cover can grow into the next slide's background.
- **One .html file.** Open it in a browser, present full screen or save it as a PDF.

![Example slides](docs/images/slides.png)

## Install

**Claude app (web or desktop)**

1. Download [`slides-by-elifka.zip`](slides-by-elifka.zip).
2. In Claude, open the **Plugins** page, choose **Add → Upload plugin** and pick the zip.
3. In a new chat, write "turn these notes into slides".

If the menu looks different, see [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**Claude Code**

Copy the `slides-by-elifka` folder into `~/.claude/skills/`.

## Your language

Write your prompt in any language and the deck comes out in that language. To get a different one, just say so: "make it in German".

## Your colors

Claude asks for the colors before it starts: your own, a ready palette, or its pick for the topic. You can also say it up front:

> Turn this document into slides. Our brand color is #0B7A75, with #FFD166 as the highlight.

> I attached our logo. Take the colors from it.

> Use the forest palette.

One color is enough; the rest is derived from it. If a color is hard to read on some background, a readable shade is used there and Claude tells you.

Ready palettes, top to bottom: `burgundy`, `forest`, `ocean`, `terracotta`, `plum`, `midnight`.

![Ready palettes](docs/images/palettes.png)

<details>
<summary>Change the palette from the command line</summary>

```bash
cd slides-by-elifka
python3 scripts/palette.py --list
python3 scripts/palette.py deck.html --theme ocean
python3 scripts/palette.py deck.html --main "#0B7A75" --highlight "#FFD166"
python3 scripts/palette.py --main "#0B7A75" --save mybrand
```

</details>

## While presenting

| Key | Action |
|---|---|
| → / space / click | Next |
| ← | Back |
| Click the bottom bar | Jump to that slide |
| F | Full screen |
| Add `?static` to the address | Still version for PDF (then Print → Save as PDF) |

## See it live

Download [`deck-template.html`](slides-by-elifka/assets/deck-template.html) and open it in a browser. The numbers on the slides are sample data.

## License

[MIT](LICENSE): use it, change it, share it. If you share the skill or a modified version, keep the "elifka" notice in the license file. The decks you make need no credit.
