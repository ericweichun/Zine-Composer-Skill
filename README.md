# Editorial Zine Composer

**English** | [繁體中文](README.zh-TW.md)

> **Turn your photos into editorial zines with a real idea, while the subject of your photo stays true to the original.**

What it is: an AI design skill that reads your material the way an editor would. It finds the idea first, then designs around it: zine pages, whole issues, posters, campaign carousels. It asks the renderer to keep the subject of your photo true to the original and transforms everything around it.

Use it in 30 seconds:

1. Copy [`SKILL.md`](SKILL.md). The whole skill is this one file, nothing to install.
2. Paste it into Claude, ChatGPT, or any assistant that can make images.
3. Attach your photos and ask in plain words, or start with the ready-made prompt below.

<p align="center">
  <img src="docs/images/showcase/seam-steam.jpg" width="66%" alt="A photographic bowl of beef noodle soup on a steel counter. The torn edge of the paper follows the real steam rising from the bowl, and everything the steam touches dissolves into a layered paper-relief night market: paper lamps that glow, a black-paper diner, one red paper stool. One small line reads 熱氣不是裝飾，是今天的收據。">
</p>

The bowl, the broth, the steel counter: photograph, kept as shot. Then follow the steam. The torn edge of the paper traces its actual contour, and everything it touches turns into layered paper. **The tear follows what flows in the scene: steam, smoke, light, water.** The line at the bottom reads 熱氣不是裝飾，是今天的收據。 *The steam isn't decoration. It's the day's receipt.*

<p align="center">
  <img src="docs/images/showcase/noodles-2up.jpg" width="100%" alt="Left: the original phone photo of a bowl of beef noodles at a night market. Right: the finished page, where the tear follows the steam.">
</p>

Most image prompts restyle the whole photo. This one asks the renderer to keep the subject as it is and transforms only what surrounds it. And it doesn't stop at single pictures: the page above is page 01 of a five-page zine the workflow built from one night's photos. The whole book is below.

---

## The prompt to start with

Grab a photo you'd be annoyed to lose (your food, your dog, your street) and paste this alongside `SKILL.md`:

```text
Keep the subject of this photo exactly as it is: the proportions, the real
colours, and where everything sits.
Rebuild everything else out of layered paper, following the shapes that are
actually in the scene.
Before you generate anything, tell me what you're protecting and what you're
about to change.
```

You'll know it worked when it tells you what it's protecting *before* it shows you a picture. If it opens with fonts and moods, the instructions didn't take. Start a fresh chat and paste again.

The whole thing is one file: [`SKILL.md`](SKILL.md). No dependencies, nothing to install, short enough to read before you decide to trust it. [Three ways to run it →](docs/INSTALLATION.md)

Every picture on this page has its request published next to it. [The exact words that made each one →](docs/EXAMPLES.md#the-requests-behind-the-pictures)

---

## One night became an issue: 《流過今夜》

This is the point of the whole system. Given one night's photographs, the workflow didn't return four pictures. It named an issue, stated a thesis, and built a book. Its own words, before it drew anything: *steam, incense and stage light each flow away, yet they leave the traces of a briefly-lived city as one book of night.*

<p align="center">
  <img src="docs/images/showcase/flow-issue-book.jpg" width="100%" alt="The issue 流過今夜 laid out as a physical zine on a table: the cover alone, then spread 01-02 open at the gutter, then spread 03-04. Steam faces smoke; light faces water.">
</p>

Every page obeys one law, **the tear is something real**:

- Cover: one continuous flow-line, and nothing else. It doesn't preview the pages; it rehearses them.
- 01 · Steam: 熱氣不是裝飾，是今天的收據。
- 02 · Smoke: the temple peels into paper only where the incense drifts. 一炷香的時間，誰也催不快。

<p align="center">
  <img src="docs/images/showcase/seam-smoke.jpg" width="62%" alt="The temple page: the tear follows the incense smoke, the roof ridgeline is the seam between photograph and paper sky, and a paler second eave floats behind like an older memory of the same roof.">
</p>

- 03 · Light: the night is a black sheet; each stage beam is a tear in it. 那三分鐘，抵過一整個禮拜。
- 04 · Water: the quietest flow closes the book. The dog, the path, the joggers stay photographic; the river side peels into paper along the real waterline.

<p align="center">
  <img src="docs/images/showcase/issue-closing.jpg" width="62%" alt="The closing page: a photographic dog on a riverside path, the river peeling into layered paper hills along the waterline, page number 04, closing line 流過之後，留下的，是我們真的在這裡。">
</p>

And the closing line answers the cover: **流過之後，留下的，是我們真的在這裡。** *After the flowing, what remains is that we were really here.*

That's what this is: a workflow that makes stories, not a skill that makes images. The whole book shares one visual bloodline, and every page remembers what the pages before it did. The register can still be play. The same workflow wrote a weekend walk up as an expedition:

<p align="center">
  <img src="docs/images/showcase/journal-trip.jpg" width="72%" alt="極近距離遠征誌 THE GREAT RIVERSIDE EXPEDITION: taped torn-edge photos joined by a red route line. The manifest lists souvenirs: none, casualties: slightly sore calves.">
</p>

Total distance 0.8 km including detours. Casualties: slightly sore calves. Conclusion: 世界很大，但今天先到巷口。

The full inventory of languages it already speaks is in [the style range →](docs/STYLE-RANGE.md)

---

## Three kinds of people use this

Every door produces a story rather than a single picture: a zine with an arc, a carousel with a sequence, an issue with spreads. Under the hood sits a full editorial system (reader movement, page functions, composition forces, a material realism gate), and how much of it you meet depends on who you are. The skill runs in three modes and picks one from how you talk.

### Just here to make something fun · FAST

FAST takes whatever you actually have, in whatever amount. One photo is enough:

<p align="center">
  <img src="docs/images/showcase/page-dog.jpg" width="66%" alt="ATTENTION MAP / RIVER PATH: a photographic dog annotated like a field survey. The bridge is filed as intermittent metal thunder, the camera as a held gaze with probable treat, route taken: none.">
</p>

One picture of a dog and one sentence: *map what it notices.* The bridge gets filed as *intermittent metal thunder*, the camera as *a held gaze, probable treat*, and the route taken is NONE.

Three photos from one night become a book. It names the idea before drawing (*night has three temperatures: broth, street, crowd*), then gives each page its own job:

<p align="center">
  <img src="docs/images/showcase/zine-3up.jpg" width="100%" alt="A three-page zine: a cover where a photographic bowl of noodles sits under the title NIGHT HAS THREE TEMPERATURES; an inside page with a scooter under HEAT LEAVES THE BOWL, THE CITY KEEPS HUMMING; a closing page of a concert crowd under BY THE LAST SONG, THE WEATHER IS INSIDE US.">
</p>

A pocketful of junk works too. Four phone photos, a metro ticket, a late-night chat log:

<p align="center">
  <img src="docs/images/showcase/personal-bilingual.jpg" width="80%" alt="A spread built from night photographs, a metro ticket and a chat log, ending on the line: I thought I would remember this.">
</p>

<p align="center"><sub>The idea it found in the pile: <em>I thought I would remember this.</em> 結果我只記得那天很累。</sub></p>

You never learn a word of the framework. You just empty your pockets.

### Shipping campaign material · DIRECTED

You control what your job already controls: audience, objective, channel, exact copy, CTA, logo, brand rules. Those go in as hard constraints. And a protected campaign still gets an editorial idea, because constraints were never an excuse to go generic.

The brief here was a fifty-year-old night-market noodle stall's anniversary. Five strings were locked: the shop name 老陳牛肉麵, the mark CHENS BEEF NOODLES, the line 同一鍋湯，滾了五十年。("same pot of broth, simmering for fifty years"), the CTA 來吃一碗。and EST. 1976.

<p align="center">
  <img src="docs/images/showcase/directed-5up.jpg" width="100%" alt="A five-frame Instagram carousel for a fifty-year-old beef noodle stall: arrival, the bowl, the vendor at the pot, the regulars, and the invitation, in dark documentary photography with black, red and gold editorial type.">
</p>

Every locked string survived verbatim, and the carousel still reads like a small zine about the stall: arrival, the pot, the hands, the regulars, the invitation. If you work in Canva or Figma, the handoff is simple: generated image as the background, your real headline and logo on top in your own type. [Production handoff →](docs/PRODUCTION-HANDOFF.md)

### The design system is yours · STUDIO

STUDIO is FAST with the controls exposed. The whole editorial system opens up, and any dimension can be marked LOCK (don't touch), GUIDE (stay inside this), or OPEN (your call). What comes out is still a zine.

The locks here: a 12-column grid, one neutral grotesk, black / warm white / one signal red, documentary photography, no texture, no torn paper. Inside them, a three-spread issue about the people who keep a night market running:

<p align="center">
  <img src="docs/images/showcase/studio-3up.jpg" width="100%" alt="Three spreads of NIGHT MARKET / ISSUE 01, all inside one locked system: an opening statement spread reading THE MARKET STAYS AWAKE BECAUSE THEY DO, a dense evidence spread with numbered documentary captions, and a quiet closing spread reading WHAT REMAINS IS THE ATTENTION.">
</p>

The system never breaks across the three spreads. What changes is what a magazine changes: an opening statement, a dense evidence field, a quiet close. And anti-convergence is never an excuse to break a LOCK.

---

## Not a filter

A different source, same law. One photograph of a flower seller, two runs, two materials: layered paper once, flat colour and vector foliage the second time. She stays true to the source in both.

<p align="center">
  <img src="docs/images/showcase/aa-person-3up.jpg" width="100%" alt="The same photograph three times: the source, a version rebuilt in layered paper, and a version rebuilt in flat vector shapes.">
</p>

Ask any model for a zine and you get cream paper, a torn edge, one loud colour and a tiny caption. Every time. That bundle is the first thing this skill isn't allowed to reach for. If it could only do this with paper, it would just be a filter with extra steps, and the release gate treats that as a failure.

The operator is called Anchored Abstraction. [How it works →](docs/ANCHORED-ABSTRACTION.md)

---

## The showcase, as one board

Everything above, curated the way the release galleries were: assembled deterministically outside the renderer, like every comparison sheet in this repository.

<p align="center">
  <img src="docs/images/showcase/gallery-board.jpg" width="100%" alt="A designed showcase board: section one is the five-page issue 流過今夜 with captions; section two is the three doors, the three-temperature zine, the noodle-stall carousel, the locked-system spreads; section three is the single pages. Dark header, numbered sections, one line per piece.">
</p>

---

## It reads first

A page shouldn't start from a style. It should start from a reason to exist.

The skill reads your material the way an editor does: which part is the idea, which part proves it, which part argues with it, which part can go. Then every page gets one job, so no page is filler. "I don't know what this is about yet" is a perfectly good brief; it'll come back with two readings and let you pick.

That's also why it works with no image generator at all. Given no renderer, you still get the thesis, the page functions, and a brief you can hand to a designer.

---

## Tested the hard way

- First-valid only: the first output that satisfies the brief is the one that counts. Zero re-rolls.
- Every output generated in its own fresh session. Pages of one issue are the only things that share context.
- Coverage: a person, a crowd and a product, in two material languages, on two renderers. 6/6.
- The suite includes a negative control: a brief where the transformation must stay switched off. It stayed off.

That record covers version `1.0.0`, the one published here.

A note on fidelity: this is a prompt, not a compositing tool. A generative renderer still redraws the image, and fidelity was judged by visual review. Scores were assigned by the maintainer, not an independent panel.

[Full validation record →](docs/VALIDATION.md)

---

[Installation](docs/INSTALLATION.md) · [Quick start](docs/QUICKSTART.md) · [Examples you can copy](docs/EXAMPLES.md) · [Everything else](docs/)

MIT licensed. See [`LICENSE`](LICENSE).
