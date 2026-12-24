<div align="center">

![Archy: diagrams that explain your project to someone who has never seen it](docs/banner.png)

[![License: MIT](https://img.shields.io/badge/license-MIT-1e1e1e)](LICENSE)
[![Version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fatharvavdeo%2Farchy%2Fmain%2F.claude-plugin%2Fplugin.json&query=%24.version&label=version&color=2f6fdd)](.claude-plugin/plugin.json)
[![Agent Skill](https://img.shields.io/badge/agent_skill-SKILL.md-2da44e)](skills/archy/SKILL.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-d97757)](#install)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-8250df)](CONTRIBUTING.md)

[Install](#install) · [Try it](#try-it) · [Gallery](#gallery) · [Make it yours](#make-it-yours) · [Contribute](CONTRIBUTING.md)

</div>

Archy is a free skill for AI coding agents. Point your agent at a repo, or describe a product, and it draws a hand-sketched diagram with clean type and real logos, ready for a README, a slide or a post.

Ask most tools for four diagrams and you get the same boxes four times. Archy works out what the story is about first, then picks the layout. A payment becomes lanes. A taxi ride becomes a map.

## Install

```bash
npx skills add atharvavdeo/archy
```

<details>
<summary>Claude Code plugin, or by hand</summary>

In Claude Code:

```
/plugin marketplace add atharvavdeo/archy
/plugin install archy@archy
```

By hand: copy `skills/archy` into your agent's skills folder.

</details>

## Try it

Open your project and ask in plain words:

> Use archy to draw how this repo works, for the README.

> Explain our checkout flow for the pitch deck.

> Make a 16:9 post showing how sync works.

You get an SVG and a 2x PNG.

## Gallery

### One real project, four different pictures

Drawn for säkring, an app that tells people what they may be owed after a road accident.

![How säkring works: a numbered flow](docs/showcase/1-how-it-works.png)

| Who talks to whom | What it is made of | How a new country is added |
|:---:|:---:|:---:|
| [![Sequence lanes](docs/showcase/2-who-talks-to-whom.png)](docs/showcase/2-who-talks-to-whom.png) | [![Architecture](docs/showcase/3-made-of.png)](docs/showcase/3-made-of.png) | [![Funnel](docs/showcase/4-new-country.png)](docs/showcase/4-new-country.png) |

### Five starting shapes

The products in these examples are invented. Click any picture to enlarge it.

| | |
|:---:|:---:|
| [![Scene map](skills/archy/assets/example-scene.png)](skills/archy/assets/example-scene.png)<br>**Scene map**: something moves through a place | [![Sequence lanes](skills/archy/assets/example-sequence.png)](skills/archy/assets/example-sequence.png)<br>**Sequence lanes**: parties take turns |
| [![Architecture](skills/archy/assets/example-architecture.png)](skills/archy/assets/example-architecture.png)<br>**Architecture**: what the system is made of | [![Numbered flow](skills/archy/assets/example-flow.png)](skills/archy/assets/example-flow.png)<br>**Numbered flow**: one thing passes through stages |
| [![Honeycomb](skills/archy/assets/example-honeycomb.png)](skills/archy/assets/example-honeycomb.png)<br>**Honeycomb**: many apps in clusters | **None of these fit?**<br>The agent designs a new shape in the same style, like the funnel above. |

## Make it yours

Fonts, colours, size and signature all change by asking:

- "Use archy with the Poppins font."
- "Swap the blue for #7c3aed and keep the rest."
- "Make it dark, and sign it @yourname."

## How it works

1. **Read.** The agent reads your repo, or your description, and asks at most five short questions.
2. **Choose.** It matches the story to a layout and tells you why.
3. **Draw.** It writes a short Python script that places the boxes, arrows and logos.
4. **Check.** It opens the image, fixes overlaps and clipped text, and checks each claim against your code.

## Good to know

- **What it runs:** short Python scripts in your working folder. Setup installs icon and font packages from npm, Playwright from pip and a Chromium download, so it needs network access. The scripts do not upload your code.
- **Look before you publish:** the agent composes every layout, so check the image first.
- **Logos** belong to their owners. Label diagrams of other companies as unofficial.

## Contributing

New layouts, fixes and ideas are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md). If Archy drew something you like, a star helps other people find it.

MIT licence. Made by [@atharvav75](https://x.com/atharvav75).
