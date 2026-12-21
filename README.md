# Editorial Zine Composer

**English** | [繁體中文](README.zh-TW.md)

Give it a set of photos. It works out what they are about, then makes an issue from them.

<p align="center">
  <img src="docs/images/real/river-2up.jpg" width="100%" alt="Left: the Li River photo with a tour boat. Right: the page, where the water behind the boat becomes layered cut paper along the wake. Line: 船一開，水一讓，江水分出一條路">
</p>

The boat, the mountains and the bank stay photographic. Only the wake behind the boat turns into layers of cut paper. The transformation starts where something in the frame actually moves: a wake, rain, smoke or light.

<p align="center">
  <img src="docs/images/real/cathedral-2up.jpg" width="80%" alt="Left: the cathedral photo, cropped above the crowd. Right: the page, with rain as a screen of vertical lines and the crowd as flat umbrella shapes. Line: 尖塔朝上，傘也朝上。">
</p>

The same method works in another material. The rain becomes a line screen, the crowd is reduced to umbrellas, and the cathedral is left as it is. It is a way to transform a photo, not a filter. [How Anchored Abstraction works →](docs/ANCHORED-ABSTRACTION.md)

## One set of photos, one issue

<p align="center">
  <img src="docs/images/real/issue-book.jpg" width="100%" alt="The five-page zine 仰角／俯角 laid out as a book on a dark table: the cover with the lit Canton Tower above a stairway whose treads turn into bands of the tower's own colours; a spread of a moon over a night street facing a MICHELIN 2026 plaque between two electric fans; a spread of a 2000 NT$ note in a bamboo basket facing a cheese-covered cutlet on a green plate.">
</p>

The input was eight photos the author took in different cities. Before any design work, the skill worked out what the set shares. Some photos look up at things you cannot take with you: a tower, the moon, a spire, a mountain. Others look down at something in your hand, such as a plate of food or a banknote. The issue is named for that split, 仰角／俯角 (looking up, looking down), and runs from the Canton Tower on the cover to a cutlet on the last page.

<p align="center">
  <img src="docs/images/real/issue-sources.jpg" width="100%" alt="Top row: the five source photos. Bottom row: the five pages made from them.">
</p>

Each page is shown with its source photo. Strangers' faces, licence plates and banknote serial numbers are cropped or blurred. Page 02 records a limitation: the image model redrew the street scene even though the request said to leave the photo unchanged. The full request sent for each page is in [RECORD.md](docs/images/real/v2/RECORD.md). How the theme was derived is in [BRIEFS.md](docs/images/real/BRIEFS.md).

## Install

Claude Code:

```bash
claude plugin install zine-composer --marketplace ericweichun/Zine-Composer-Skill
```

ChatGPT, the Claude app or any other assistant that can generate images: copy [`SKILL.md`](SKILL.md) into the chat or the project instructions, attach your photos and describe what you want.

> Make a small zine from these photos. Before you design anything, tell me what it is about.

If the first reply talks about your photos, the setup worked. If it starts with fonts and mood, open a new chat and paste the file again. [Other ways to install →](docs/INSTALLATION.md)

## The subject keeps every pixel

Image models redraw the whole picture, even when asked to keep the subject. On the last page, 82,873 of the cutlet's 82,874 pixels differ from the source photo. [`tools/pixel_true.py`](tools/pixel_true.py) locates the subject, pastes the original pixels back and compares them one by one. After compositing, the difference is 0. CI checks it again on every pull request.

<p align="center">
  <img src="docs/images/pixel-true/05-cutlet-board.jpg" width="100%" alt="Four panels: the rendered closing page; a heatmap where the whole cutlet is red because the image model redrew it; the composited page; the same heatmap now green, zero pixels differ.">
</p>

Scope: the guarantee covers only the area inside the mask. A rotated subject is not handled. Edges keep a two-pixel blend. [Usage and limits →](docs/PIXEL-TRUE.md)

## Three modes

It chooses the mode from how you ask.

- **FAST.** Drop in photos, ticket stubs or chat screenshots. No terms to learn.
- **DIRECTED.** Event and brand material. Copy, CTA and logo stay exactly as given, and the page still has a point of view.
- **STUDIO.** You set the grid, type and palette, and mark each one LOCK, GUIDE or OPEN. It works within those limits.

Early examples of all three modes are in [docs/EARLIER-EXAMPLES.md](docs/EARLIER-EXAMPLES.md).

---

[Install](docs/INSTALLATION.md) · [Quick start](docs/QUICKSTART.md) · [Examples](docs/EXAMPLES.md) · [Pixel-true](docs/PIXEL-TRUE.md) · [Validation](docs/VALIDATION.md) · [All docs](docs/)

Version 1.0.0 · MIT licensed, see [`LICENSE`](LICENSE).
