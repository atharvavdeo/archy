---
name: archy
description: Turns an app, repo or product into hand-drawn explainer diagrams with clean type and real logos, choosing the layout from the story (scene map, sequence lanes, architecture, numbered flow, honeycomb). Use for README diagrams, hackathon slides and social posts explaining how something works.
---

# Archy

A stranger should understand what was built and how it works from the image alone. Look at `assets/example-flow.png` (flow) and `assets/example-honeycomb.png` (many apps) before designing: match its feel, not its content.

This skill needs its `scripts/` and `assets/` folders. If they are not next to this file, the copy is incomplete: ask the user to install the full skill with `npx skills add atharvavdeo/archy` (source: https://github.com/atharvavdeo/archy) and stop until they have.

## 1. Understand first
- Read the repo: README, entry points, core logic, data models, config, dependencies. Read only what is needed.
- Write down: who uses it, the trigger, each step, the rules that decide things, what is stored, where AI is used, what fails and what happens then, where a person steps in, the tech stack.
- Draw only what exists. Mark planned or simplified parts.

## 2. Ask before building
Ask only what the repo and request do not already answer, at most five short questions:
which diagrams, who reads it, which example carries the story, what the reader must remember, what to leave out.

## 2b. Choose the shape from the story
The style stays the same; the layout does not. Decide what the reader must see, then pick. Never default to the last layout used.
| The story is mostly about | Layout | Reference |
|---|---|---|
| Something moving through a real place (ride, delivery, field work) | Scene map: draw the place, pin numbered cards to where each thing happens | `assets/example-scene.png` |
| Parties taking turns (payments, sign-in, approvals) | Sequence lanes: one lane per party, time left to right | `assets/example-sequence.png` |
| What the system is made of and how parts connect | Architecture: zones, components, data stores, labelled connectors | `assets/example-architecture.png` |
| One object passing through ordered stages | Central flow: straight numbered timeline | `assets/example-flow.png` |
| Very many apps in clusters | Honeycomb map (section 6b) | `assets/example-honeycomb.png` |

- None fits: invent a new shape (state cycle, funnel, layered stack, before and after) in the same style.
- A series of posts: no two images share a layout. State each choice and its one-line reason before drawing.
- `scripts/examples.py` shows how all five are built. Borrow the parts, redraw the composition.

## 3. Tell a story
- Title (the product name), one plain-language promise, one three-beat motto in blue ("Devices send. The server records. Others catch up.").
- Cast: 2 or 3 named people or systems with a short quoted line each.
- One concrete example carried through every step (a real file, message or order, with its size or value).
- Always show one thing going wrong and how it recovers.
- End with the payoff: what the user finally gets.

## 4. Choose the set
Only what the project needs, usually 1 to 4:
- Flow (default): the main action, step by step.
- Overview: people, system, services, storage.
- Lifecycle: states and what moves an item between them.
- Deep dive: the one clever part (agent loop, retrieval, fallback, evaluation).
- Banner: title, promise, stack chips, tile mosaic.

## 5. Writing
- Full methodology in plain words. No function, file or variable names.
- Step title: one verb or two words. Body: up to 2 lines, about 55 characters each.
- One tag per step naming the crucial fact ("resumable", "async", "check first").
- Real numbers and rules beat adjectives. Never invent a number or feature.
- Arrows that leave the main line are explained by the box they reach.
- No emojis, no filler.

## 6. Layout for the flow diagram (1600 x 1000)
| Zone | Position | Content |
|---|---|---|
| Header | y 40-185, left x 60 | title 64, promise 22, motto 18 |
| Tiles | top right, one row of seven 62px tiles | hatched colours mixed with icons or logos |
| Cast | x 60-330 | boxes level with the step they act on |
| Core | x 400-1150, y 205-970 | grey panel, yellow hatched inner panel, the steps |
| Timeline | x 470 | straight vertical line, numbered circles |
| Step cards | x 520-1110, height 96, pitch 110 | title, body, tag at top right |
| Side | x 1220-1540 | failure box and storage panel |
| Footnote | y 988 | caveats |

- (Central flow) The timeline is straight and reads top to bottom. No U-turns, loops or winding routes.
- At most 6 steps per image. More than that: merge or split into a second diagram.
- Overview, lifecycle and banner keep the same colours, borders, type and header.

## 6b. Map layout (many apps)
Style B, the alternative to the central flow. Suggest it when there are more than about 8 apps or several flows. Number the notes in reading order, starting top left.
- Every app is its own honeycomb cell (logo above name), clustered by job: front door, services, data, control, monitoring, delivery. Use `hexa` and `comb`.
- Never merge or drop apps to save space. Make the canvas bigger (2000 x 1340).
- The core cluster sits in the hatched panel. Other clusters sit around it, not in a fixed number of columns.
- Curved arrows (`curve`) show what travels. Each has a numbered note saying what happens and why (`note`), 2 to 3 lines.
- One colour per flow. Purple is allowed for control and monitoring.
- No official logo: show initials and the name.

## 7. Whitespace
- Outer margin 60px on every side. Nothing touches it.
- At least 14px between cards, 40px between columns (arrow lanes live there).
- Text padding inside boxes: 18px or more.
- Hatching only as a frame or small tile, never directly behind text.
- Align edges to shared x and y values. A box sits level with what it connects to.
- Arrows run in straight or right-angle lanes. They never cross text or each other.
- Crowded: cut words, then split the diagram. Never shrink body text below 14px.
- Large empty area: move boxes to balance the columns, do not add filler.

## 8. Colour and type
| Use | Colour |
|---|---|
| Text and borders | #1e1e1e |
| Secondary text | #555555 |
| Main flow | #2f6fdd |
| Success, delivery | #2da44e |
| Failure, risk | #d9363e |
| Core highlight (hatch) | #f4c430 |
| Neutral hatch, panels | #c9c9c9, #eeeeee |

White background. Colour carries meaning; do not add new hues (official logo colours are the exception). Purple or orange only when a diagram truly has a fourth category, such as a human step.
Type: Space Grotesk bold for titles, Inter for everything else. Never a handwriting font: the art is hand-drawn, the text is clean.

### Custom fonts and colours
The palette and type above are defaults. If the user asks for their own, use theirs and keep the roles:
- Colours: change the constants at the top of the copied `draw.py` (INK, BLUE, GREEN, RED, YELLOW and so on).
- Fonts: install the `@fontsource` package for the font and change the names inside `render()`. For a local font file, point `render()` at it.
- Check contrast and text fit again after any change.

## 9. Apps, names and tech stack
- Take the stack from dependency files and code, not guesses. Show only what is used.
- Put each logo where it does its job (database logo on the storage box), plus the banner tiles.
- Sources, in order: `simple-icons` (most products), `devicon` (developer tools, clouds), `@lobehub/icons-static-svg` (AI models and providers). All are npm packages.
- Not found there: ask the user for the official logo file. Without one, write the name in a plain tile and say so. Do not search the web for logos.
- Keep the logo's shape and official colour. No redrawing, stretching or hatching over it. Sketch style goes on the tile around it.
- People in examples are invented first names, never real private individuals.

## 10. Generate
Setup, in an empty working folder:
```
npm install   # after copying scripts/package.json into the working folder
pip install playwright==1.63.0 && playwright install chromium
```
Copy `scripts/draw.py` there, write one short script per diagram that does `from draw import *`, places boxes with the zones above, and ends with `render('name')`. It writes SVG and a 2x PNG. Slides use the same size scaled, or width 1600 and height 900 with fewer words.
Brand colour for a simple-icons logo: pass `color=` with the hex from the package data.

## 11. Check before delivering
Open every PNG and look. Fix: overlaps, clipped or overflowing text, boxes touching, crossing arrows, missing arrowheads, unreadable text at half size. Verify every claim against the code. Then deliver PNG, SVG and a Markdown embed line.

