# Installation

The whole skill is one file: [`SKILL.md`](../SKILL.md). Everything else in this
repository is documentation and evidence.

Pick the row that matches you.

| You | Go to |
|---|---|
| I just want to try it in a chat window | [Option A](#option-a--paste-it-into-a-chat) |
| I use Claude Code, or another agent with a skills folder | [Option B](#option-b--install-it-as-a-skill) |
| I'm wiring it into something I'm building | [Option C](#option-c--integrate-it) |

---

## Option A — paste it into a chat

Works in Claude, ChatGPT, or any assistant that accepts a long instruction and
can generate images. Nothing to install.

1. Open [`SKILL.md`](../SKILL.md) and copy the whole file.
2. Paste it into a new conversation. If your assistant has a persistent
   instructions field — Claude Projects, ChatGPT custom instructions — paste it
   there instead, so it applies to every message.
3. Attach your photos or notes and ask for what you want, in plain language.

> Turn these photos and notes into a small editorial zine. Find the strongest
> idea first and tell me what it is before you design anything.

**You'll know it worked** when the reply leads with an *idea* — a thesis about
what your material is actually about — rather than jumping straight to a layout
or a style description. If it starts describing fonts and colours first, the
instructions did not take; start a fresh conversation and paste again.

**What you get:** the editorial thinking, the page plan, and rendered images if
your assistant can generate them. Exact text inside generated images will not be
reliable — see [exact text and assets](#exact-text-and-assets).

---

## Option B — install it as a skill

### Claude Code, one command

```bash
claude plugin install zine-composer --marketplace ericweichun/Zine-Composer-Skill
```

This needs Claude Code 2.1.275 or later. On older versions, or from inside a
session, it is two steps:

```text
/plugin marketplace add ericweichun/Zine-Composer-Skill
/plugin install zine-composer@zine-composer
```

The plugin is this repository: [`.claude-plugin/plugin.json`](../.claude-plugin/plugin.json)
points at the root `SKILL.md`, so there is no second copy to drift. Start a new
session after installing. `claude plugin details zine-composer@zine-composer`
should list one skill, `zine-composer`.

### Any runtime with a skills folder, by hand

```bash
git clone https://github.com/ericweichun/Zine-Composer-Skill.git
mkdir -p ~/.claude/skills/zine-composer
cp Zine-Composer-Skill/SKILL.md ~/.claude/skills/zine-composer/
```

That is the Claude Code location (`~/.claude/skills/` for every project, or
`.claude/skills/` inside one project). Other runtimes have their own folder;
the file is the same.

Then ask for an editorial zine, a visual essay, a publication system, or a
source-preserving photo abstraction. The runtime should pick the skill on its
own.

**You'll know it worked** the same way as Option A: the reply starts with the
idea, not the styling.

If your runtime supports explicit invocation, `$zine-composer` names it
directly. That syntax is a convention of certain agent runtimes, not something
that works in an ordinary chat window.

---

## Option C — integrate it

The skill is renderer-agnostic. The only hard requirement is that your host can
put `SKILL.md` into the model's instruction context.

Output quality then depends on what else you provide:

- **text and file input** — the minimum;
- **image input** — for source photographs and references;
- **an image generator** — for finished visuals rather than briefs;
- **deterministic layout or typesetting** — for exact production output;
- **conversational state** — so multi-page work can carry Issue DNA and Spread
  State across turns.

### With no image generator

The skill still returns the editorial intermediate representation, the thesis,
page and spread functions, composition and typography strategy, Issue DNA,
surface adaptation, rendering briefs and a production handoff specification.

Treat that output as an art-direction brief. It is a genuinely useful thing to
hand to a designer.

---

## Exact text and assets

Image generators are not typesetting systems. Do not rely on generated imagery
for body copy, customer quotes, legal text, statistics that must be correct,
logos, QR codes, or fidelity-critical evidence images.

The skill separates these into layers so the exact material can be composited
over the generated image:

```text
generative visual layer
+ deterministic text layer
+ protected asset layer
+ production marks layer
```

If you work in Canva, Figma, InDesign or similar, the practical version is:
treat the generated image as a background, then set the real headline, logo and
QR code on top with your own type. See
[`PRODUCTION-HANDOFF.md`](PRODUCTION-HANDOFF.md).

---

## First tests worth running

These five prompts exercise different behaviour. The last one matters most: it
checks that a capability does *not* fire when it shouldn't.

**FAST**
> Make a strange but readable zine from this one sentence and these photos.

**DIRECTED**
> Turn this campaign pack into a mobile editorial carousel. Keep the exact
> product name, CTA, quote, statistic and logo.

**STUDIO**
> Keep my grid, type system, palette and photography LOCKED. Use the skill only
> for hierarchy, sequence, density and spread relationships.

**Anchored Abstraction**
> Keep the real subject, spatial relationships and natural colours. Compress the
> busy background into source-derived abstract forms.

**Negative control**
> Use this photograph in a clean editorial layout.

The negative control should produce a clean layout — no source abstraction, no
torn paper, no collage. If it reaches for those anyway, the skill is being
treated as a style preset rather than a decision layer.

---

## Multi-page work

For an issue, don't ask a renderer to improvise eight unrelated pages in one
step. Let the skill hold the structure:

```text
Issue Arc → Issue DNA → Spread Roles → Spread State
  → page briefs → render → state update → next spread
```

A renderer may still generate a full issue in one pass, but issue-level state
should be maintained independently of it.
