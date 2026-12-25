---
name: archy
description: Turns an app, repo or product into hand-drawn explainer diagrams with clean type and real logos, choosing the layout from the story (scene map, sequence lanes, architecture, numbered flow, honeycomb). Also draws by hand in felt-tip, notebook or watercolour, and turns benchmarks and dull numbers into pictures. Use for README diagrams, hackathon slides and social posts explaining how something works, and whenever someone wants a picture that feels human, in any words, such as hand-drawn, human-like, doodle, sketch, whiteboard, artistic, aesthetic, unique, out of the box, not boring, "doesn't look like AI", "like I drew it myself".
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

## 2c. By hand
Switch to `scripts/hand.py` when the user wants the picture to feel made by a person. Listen for the wish, not the exact word. It arrives misspelt, half-finished, in any language, or as a complaint:
- A way of making it: drawn, sketch, doodle, scribble, whiteboard, notes, paint, crayon, "like on paper".
- A feeling: human, warm, cute, fun, aesthetic, artsy, cool, crazy, premium, "surprise me", "next level".
- A complaint: boring, plain, too corporate, too clean, "looks like AI", "looks like every other diagram".
- A comparison: a picture they attach, "like Excalidraw", "like a storybook", "like my notebook".

Naming a medium below picks it. A feeling alone means you pick, by the story. A formal request (docs, a spec, a client report) with no such wish keeps the house style. If it could be either, draw by hand and say in one line that a clean version is available. Never ask the user to name a style first.

Also offer it when the story is mostly numbers. Sections 1 to 3, 5, 9 and 11 still apply. Sections 6, 6b and 8 do not: compose the page freely.

| The story wants to | Medium | Reference |
|---|---|---|
| Be read fast: a system, a comparison, benchmark results | `marker`: felt-tip on white, hatching, big numbers | `assets/example-hand-marker.png` |
| Show its working: a sum, a cause, a trade-off, something being learned | `notebook`: squared paper, ballpoint, pencil, highlighter, red-pen notes | `assets/example-hand-notebook.jpg` |
| Take the reader somewhere: a journey, a place, a cover picture | `wash`: dip pen and watercolour | `assets/example-hand-wash.jpg` |

Say which medium and why in one line. Open its reference image and read its function in `scripts/examples_hand.py` before writing yours. One medium per picture. If the user asks for something none of them covers (chalk, blueprint), start from the nearest and pass new colours to `page()`.

**Find the idea before drawing**
1. Write the one sentence the reader should repeat to a friend. It becomes the title.
2. List every real number: from the repo, its benchmarks, its docs, or a measurement you run now. Work out what follows from them (ratio, share, cost per item) and keep the sum.
3. Ask what the number looks like. 23,863 pages read is a wall of squares. 12,855 km is a sea. 63 in 100 is a block of people. Draw that thing, at the right scale.
4. Put the plain and the surprising side by side in the same units, then show what the better one costs.
5. Three parts at most, each answering the question the one before it raises.

**Turn numbers into drawings**
| The number is | Draw |
|---|---|
| Two or more amounts | `bars`, lengths to one scale, value written at the end |
| A share or a chance | `grid` of 100 squares, some filled |
| Work over time or per machine | `grid` with a row per machine and a column per time slot, one colour per kind of work |
| Growth or a limit | `plot` with its `curve`, two or three points named on the line |
| A sum | Written out line by line, answer ringed |
| A distance or duration | A scene with every object at its true position |
| One result that matters | `stat`: number, meaning, how it was measured |

- Lengths, areas and positions are exact. Only the pen wobbles. A bar too small to see gets a note saying so, never a longer bar.
- Give a range when runs differed, and say whether lower or higher is better if it is not obvious.
- The foot of the picture says where the numbers came from: measured (machine, version, runs) or worked out (assumptions). Say what is invented.
- No real numbers and no way to get them: leave numbers out and draw the mechanism.

**Make it look like a person drew it**
- Vary size a lot: one thing huge, notes small. Leave some paper empty.
- Colour only what the reader should look at. The rest stays in ink.
- Add what a person would: a ring round the answer, an underline, an arrow from a note, a small scene. Two or three per picture, each pointing at something true.
- Keep logos clean with `logo`; draw around them.
- Notes sit beside what they explain. Words never cross a line or a box edge.
- Text no smaller than 15.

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
Type: Space Grotesk bold for titles, Inter for everything else. No handwriting fonts in this style: the art is hand-drawn, the text is clean. Section 2c has its own fonts.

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
For section 2c copy `scripts/hand.py` instead, start with `from hand import *` and `page('marker')`, and end with `save('name')`. It prints words that collide, cross a box edge or leave the page: fix every line, then still look at the image, because it cannot see words crossing arrows. Change `seed` in `page()` for a different hand.
Brand colour for a simple-icons logo: pass `color=` with the hex from the package data.

## 11. Check before delivering
Open every PNG and look. Fix: overlaps, clipped or overflowing text, boxes touching, crossing arrows, missing arrowheads, unreadable text at half size. Verify every claim against the code. Then deliver PNG, SVG and a Markdown embed line.

