<div align="center">

![Archy: diagrams that explain your project to someone who has never seen it](docs/banner.png)

[![License: MIT](https://img.shields.io/badge/license-MIT-1e1e1e)](LICENSE)
[![Version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fatharvavdeo%2Farchy%2Fmain%2F.claude-plugin%2Fplugin.json&query=%24.version&label=version&color=2f6fdd)](.claude-plugin/plugin.json)
[![Agent Skill](https://img.shields.io/badge/agent_skill-SKILL.md-2da44e)](skills/archy/SKILL.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-d97757)](#install)
[![Listed on skills.sh](https://img.shields.io/badge/listed%20on-skills.sh-1e1e1e)](https://www.skills.sh/atharvavdeo/archy/archy)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-8250df)](CONTRIBUTING.md)

[![Featured on Plug and Ship](https://plugandship.dev/badge/archy.svg)](https://plugandship.dev/p/archy)
[![Listed on Claude Code Marketplace](https://www.claudemarketplace.net/badge/listed.svg)](https://www.claudemarketplace.net/skills/archy)

[Website](https://archy-skill.vercel.app) · [Install](#install) · [Try it](#try-it) · [Gallery](#gallery) · [Make it yours](#make-it-yours) · [Contribute](CONTRIBUTING.md)

</div>

Archy is a free skill for AI coding agents. Point your agent at a repo, or describe a product, and it draws a hand-sketched diagram with clean type and real logos, ready for a README, a slide or a post.

Ask most tools for four diagrams and you get the same boxes four times. Archy works out what the story is about first, then picks the layout. A payment becomes lanes. A taxi ride becomes a map.

## Install

```bash
npx skills add atharvavdeo/archy
```

One command for Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, Windsurf, Cline, OpenCode and other agents that read `SKILL.md`. Your agent needs to run shell commands, with Python 3 and Node.js installed.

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

> Use archy to draw our benchmark results in a style nobody expects.

You get an SVG and a 2x PNG.

## Gallery

Click any picture to enlarge it.

### The main work: a whole system in one picture

How Spotify gets a song to your ear. Every part has its real logo, every step is numbered and explained, and the sizes are drawn to scale.

[![How a song reaches your ear: the Spotify architecture from the studio file to your headphones, in nine numbered steps](skills/archy/assets/example-system.png)](skills/archy/assets/example-system.png)

### The story picks the shape

**Numbered flow.** One thing passes through stages: a file syncing in Google Drive.

![How Google Drive syncs a file, drawn as a numbered flow](docs/showcase/google-drive-sync.png)

**Sequence lanes.** Parties take turns: a Razorpay payment.

![How a Razorpay payment works, drawn as sequence lanes](docs/showcase/razorpay-payment.png)

**Architecture.** What a system is made of: Webex Meetings.

![Webex Meetings architecture](docs/showcase/webex-architecture.png)

| | |
|:---:|:---:|
| [![Scene map](skills/archy/assets/example-scene.png)](skills/archy/assets/example-scene.png)<br>**Scene map**: something moves through a place | [![Honeycomb](skills/archy/assets/example-honeycomb.png)](skills/archy/assets/example-honeycomb.png)<br>**Honeycomb**: many apps in clusters |

When none of the five fits, the agent designs a new shape in the same style.

### When you want something new

Archy draws in its own style unless you ask for something different. Say "out of the box", "unique" or "not boring" and it changes pens. The parts, steps and numbers stay the same.

**Watercolour.** For a place or a journey.

![The sea between Mumbai and four servers, painted in watercolour with cities at their true distance](skills/archy/assets/example-hand-wash.jpg)

| | |
|:---:|:---:|
| [![Woodblock style](skills/archy/assets/example-hand-woodblock.jpg)](skills/archy/assets/example-hand-woodblock.jpg)<br>**Woodblock**: how Spotify streams a song | [![Warli style](skills/archy/assets/example-hand-warli.jpg)](skills/archy/assets/example-hand-warli.jpg)<br>**Warli**: TCP and UDP lose one packet |
| [![Marker style](skills/archy/assets/example-hand-marker.png)](skills/archy/assets/example-hand-marker.png)<br>**Marker**: comparisons and results | [![Notebook style](skills/archy/assets/example-hand-notebook.jpg)](skills/archy/assets/example-hand-notebook.jpg)<br>**Notebook**: shows its working |

<sub>The Warli style is inspired by the wall paintings of the Warli people of western India.</sub>

<sub>The Spotify, Google Drive, Razorpay and Webex diagrams are unofficial explainers made from public sources. Archy is not affiliated with those companies, and their logos belong to them. ZipCab and ShopMint are invented.</sub>

### One project, four different pictures

Drawn for säkring, an app that tells people what they may be owed after a road accident.

| | |
|:---:|:---:|
| [![How säkring works](docs/showcase/1-how-it-works.png)](docs/showcase/1-how-it-works.png)<br>**How it works**, as a numbered flow | [![Who talks to whom](docs/showcase/2-who-talks-to-whom.png)](docs/showcase/2-who-talks-to-whom.png)<br>**Who talks to whom**, as sequence lanes |
| [![What it is made of](docs/showcase/3-made-of.png)](docs/showcase/3-made-of.png)<br>**What it is made of**, as an architecture | [![How a new country is added](docs/showcase/4-new-country.png)](docs/showcase/4-new-country.png)<br>**How a new country is added**, as a funnel |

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
