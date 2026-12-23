<div align="center">

# Archy

**Diagrams that explain your project to someone who has never seen it.**

[![License: MIT](https://img.shields.io/badge/license-MIT-1e1e1e)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-SKILL.md-2f6fdd)](skills/archy/SKILL.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-d97757)](#install)
[![skills CLI](https://img.shields.io/badge/npx_skills_add-atharvavdeo%2Farchy-2da44e)](#install)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-8250df)](CONTRIBUTING.md)

![How an app works, drawn by Archy](docs/showcase/1-how-it-works.png)

</div>

Archy is an agent skill. Point your AI agent at a repo, or describe a product, and it draws hand-sketched diagrams with clean type and real logos. It picks the shape from the story, so a payment flow does not look like a system map.

## Install

Any agent that reads Agent Skills:

```
npx skills add atharvavdeo/archy
```

Claude Code:

```
/plugin marketplace add atharvavdeo/archy
/plugin install archy@archy
```

By hand: copy `skills/archy` into your agent's skills folder.

## Use

Ask in plain words, inside your project:

- "Use archy to draw how this repo works, for the README."
- "Explain our checkout flow for the pitch deck."
- "Make a 16:9 post showing how sync works."

You get SVG and a 2x PNG.

## Make it yours

Want another font, your brand colours, a different size or your handle in the corner? Just ask your AI agent to make the change:

- "Use archy with the Poppins font."
- "Swap the blue for #7c3aed and keep the rest."
- "Make it dark, and sign it @yourname."

## A real project, four pictures

![Who talks to whom](docs/showcase/2-who-talks-to-whom.png)
![What it is made of](docs/showcase/3-made-of.png)
![How a new country is added](docs/showcase/4-new-country.png)

## Five starting shapes

| Your story is about | You get |
|---|---|
| Something moving through a place | Scene map |
| Parties taking turns | Sequence lanes |
| What the system is made of | Architecture |
| One thing passing through stages | Numbered flow |
| Many apps in clusters | Honeycomb map |

When none fits, the agent designs a new one in the same style. The products below are invented.

![Scene map](skills/archy/assets/example-scene.png)
![Sequence](skills/archy/assets/example-sequence.png)
![Architecture](skills/archy/assets/example-architecture.png)
![Flow](skills/archy/assets/example-flow.png)
![Honeycomb](skills/archy/assets/example-honeycomb.png)

## What it runs

The skill writes short Python scripts in your working folder and runs them. Setup installs icon and font packages from npm, Playwright from pip, and a Chromium download for rendering, so it needs network access. It sends your code nowhere of its own accord.

## Good to know

- The agent composes each layout, so look over the image before you publish it.
- Company logos belong to their owners. Label diagrams of other companies as unofficial.

## Contributing

New layouts, fixes and ideas are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md).

MIT licence. Made by [@atharvav75](https://x.com/atharvav75).
