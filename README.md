# Editorial Zine Composer

**English** | [繁體中文](README.zh-TW.md)

Give it a pile of photos. It decides what the issue is about, then makes the issue.

<p align="center">
  <img src="docs/images/real/issue-book.jpg" width="100%" alt="The five-page zine 仰角／俯角 laid out as a book on a dark table: the cover with the lit Canton Tower above a stairway whose treads turn into bands of the tower's own colours; a spread of a moon over a night street facing a MICHELIN 2026 plaque between two electric fans; a spread of a 2000 NT$ note in a bamboo basket facing a cheese-covered cutlet on a green plate.">
</p>

Eight of Eric's phone photos went in: a tower, a moon over a street, a guabao shop, a banknote at a shrine, a cutlet, a river, a cathedral in the rain, a mountain ridge. Before drawing anything, the skill wrote down what it saw. Five of the photos look up at things too big to carry home. The rest look down at things you hold in your hand. So the issue is called 仰角／俯角 (looking up, looking down), and it runs from the tower to the plate. The MICHELIN plaque is the page that argues back: a ranking handed down from above, standing at counter height next to two old fans.

The cover reads 廣州塔六百多公尺，從最下面那一階看上去，好像也沒有說很遠 (*the tower is six hundred-odd metres; from the bottom step it doesn't look that far*). The last page answers it: 抬頭看的那些都還在，這一盤倒是吃完了 (*the things I looked up at are all still there; this plate, though, I finished*).

<p align="center">
  <img src="docs/images/real/issue-sources.jpg" width="100%" alt="Top row: the five source photos. Bottom row: the five pages made from them.">
</p>

Each page under the photo it came from. Strangers' faces, licence plates and the banknote's serial numbers are cropped or blurred. Page 02 shows a limit: asked to leave the street photo untouched, the renderer redrew it anyway, and the cloud and the cars moved. The exact request behind every page is in [RECORD.md](docs/images/real/v2/RECORD.md); the reading and the thesis it wrote before rendering are in [BRIEFS.md](docs/images/real/BRIEFS.md).

## Use it

Claude Code, one command:

```bash
claude plugin install zine-composer --marketplace ericweichun/Zine-Composer-Skill
```

Anywhere else (ChatGPT, the Claude app, any assistant that makes images): copy [`SKILL.md`](SKILL.md), paste it into the chat or a project's instructions, attach your photos and ask plainly.

> Make a small zine from these photos. Tell me what it's about before you design anything.

It took if the reply opens with an idea about your photos. If it opens with fonts and moods, start a new chat and paste again. [Other ways to install →](docs/INSTALLATION.md)

## The photo stays the photo

A renderer told to keep the subject still redraws it. On the closing page, 82,873 of the cutlet's 82,874 pixels differ from Eric's photo. [`tools/pixel_true.py`](tools/pixel_true.py) finds where the renderer put the subject, pastes the photo's own pixels back and checks every one of them.

<p align="center">
  <img src="docs/images/pixel-true/05-cutlet-board.jpg" width="100%" alt="Four panels: the rendered closing page; a heatmap where the whole cutlet is red because the renderer redrew it; the composited page; the same heatmap now green, zero pixels differ.">
</p>

CI checks the published page again on every pull request. It covers only what the mask covers, refuses a subject the renderer rotated, and blends a two-pixel edge. [Usage and limits →](docs/PIXEL-TRUE.md)

## The tear follows something real

Two standalone pages. On the river, paper starts at the boat's wake and nowhere else. At the cathedral, the rain is the boundary, and the crowd under it turns into umbrellas with no one's face.

<p align="center">
  <img src="docs/images/real/river-2up.jpg" width="100%" alt="Left: the Li River photo with a tour boat. Right: the page, where the water behind the boat becomes layered cut paper along the wake. Line: 船一開，水一讓，江水分出一條路">
</p>

<p align="center">
  <img src="docs/images/real/cathedral-2up.jpg" width="80%" alt="Left: the cathedral photo, cropped above the crowd. Right: the page, with rain as a screen of vertical lines and the crowd as flat umbrella shapes. Line: 尖塔朝上，傘也朝上。">
</p>

It is an operator, not a look: the tower page uses flat vector bands, the moon page uses no transformation at all. [How Anchored Abstraction works →](docs/ANCHORED-ABSTRACTION.md)

## Three ways to talk to it

It picks the mode from how you ask.

- **FAST.** Empty your pockets: photos, a ticket stub, a chat log. You never learn the framework.
- **DIRECTED.** Campaign work. Exact copy, CTA and logo are locked; the page still gets an idea.
- **STUDIO.** Your grid, type and palette, each marked LOCK, GUIDE or OPEN. It works inside them.

Earlier examples of all three, mostly from an older batch of Eric's photos, are in [earlier examples](docs/EARLIER-EXAMPLES.md).

---

[Install](docs/INSTALLATION.md) · [Quick start](docs/QUICKSTART.md) · [Examples](docs/EXAMPLES.md) · [Pixel-true](docs/PIXEL-TRUE.md) · [How it was tested](docs/VALIDATION.md) · [Everything else](docs/)

Version 1.0.0 · MIT licensed, see [`LICENSE`](LICENSE).
