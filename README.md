# Animated Slides for Claude

Give Claude your notes and get slides people want to look at, and ideas they walk out believing. Very little text, purposeful motion, your own colors, your own language.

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

1. Download [`animated-slides.zip`](animated-slides.zip).
2. In Claude, open the **Plugins** page, choose **Add → Upload plugin** and pick the zip.
3. In a new chat, write "turn these notes into slides".

If the menu looks different, see [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**Claude Code**

Copy the `animated-slides` folder into `~/.claude/skills/`.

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
cd animated-slides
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

Download [`deck-template.html`](animated-slides/assets/deck-template.html) and open it in a browser. The numbers on the slides are sample data.

## Questions

**How do I make animated slides with Claude?**
Install this skill, paste your notes in a new chat and write "turn these notes into slides". Claude asks for your colors, then gives you one animated HTML file.

**Can Claude make a presentation in my brand colors?**
Yes. Give it a hex code or your logo. One color is enough; the rest of the palette comes from it.

**Do I get a PowerPoint file?**
No. You get an HTML file that opens in any modern browser and can be saved as a PDF. If you need an editable .pptx, use a PowerPoint skill instead.

**Can I make slides in a language other than English?**
Yes. The deck follows the language you write in.

**Does it work in Claude Code?**
Yes. Copy the folder into `~/.claude/skills/`.

## License

[MIT](LICENSE): use it, change it, share it. If you share the skill or a modified version, keep the license file with it. The decks you make need no credit.
