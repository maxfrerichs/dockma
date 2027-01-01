---
name: dockma
description: Docker Engine in a small Linux VM on your Mac, drawn as an exploded assembly drawing on drafting film.
colors:
  paper: "#f3f4f1"
  grid: "#e4e6e2"
  film: "#ffffff"
  ink: "#15181c"
  muted: "#4d535b"
  line: "#9aa0a8"
  blue: "#2350ff"
  on-blue: "#ffffff"
  paper-dark: "#0f1317"
  grid-dark: "#1a2026"
  film-dark: "#161c22"
  ink-dark: "#e6e8ea"
  muted-dark: "#a7aeb6"
  line-dark: "#56606b"
  blue-dark: "#6f8cff"
  on-blue-dark: "#0f1317"
typography:
  wordmark:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(60px, 8vw, 92px)"
    fontWeight: 700
    lineHeight: 0.95
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(28px, 3.4vw, 38px)"
    fontWeight: 700
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "21px"
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  label:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1
    letterSpacing: "0em"
  body:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: "0em"
  body-small:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.55
    letterSpacing: "0em"
  mono:
    fontFamily: "Paper Mono, ui-monospace, Menlo, monospace"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.6
    letterSpacing: "0em"
rounded:
  none: "0px"
  callout: "50%"
spacing:
  grid: "24px"
  gutter: "24px"
  gutter-wide: "40px"
  section: "64px"
components:
  button-copy:
    backgroundColor: "{colors.blue}"
    textColor: "{colors.on-blue}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "10px 16px"
  button-copy-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  code-block:
    backgroundColor: "{colors.film}"
    textColor: "{colors.ink}"
    typography: "{typography.mono}"
    rounded: "{rounded.none}"
    padding: "18px 20px"
  callout-number:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.callout}"
    size: "23px"
  callout-number-active:
    backgroundColor: "{colors.blue}"
    textColor: "{colors.on-blue}"
  nav-cell:
    textColor: "{colors.ink}"
    padding: "15px 20px"
  nav-cell-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  title-block-link:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    padding: "9px 16px"
  title-block-link-hover:
    backgroundColor: "{colors.blue}"
    textColor: "{colors.on-blue}"
---

# Design System: dockma

## Overview
**Creative North Star: "FIG. 1, the Assembly Drawing"**

The site is a technical drawing of dockma taken apart. The Mac sits at the base. dockmad, the vsock link and the Linux guest lift above it on one explode axis. Each part has a number, and a parts list names it. The page reads as one sheet of drafting film: a ruled frame, a title block at the end, content hung on baselines and leader lines.

The ink does the work. Black ink comes in two weights, a hairline and a full line. One blue ink marks the request path, the focused part, links and the primary action. Everything else is structure. The lettering is one grotesque, Archivo, in sentence case, as on a modern engineering drawing. A monospaced face, Paper Mono, marks only literal text: commands, paths, flags, versions and numbers. The drawing refuses the dark terminal landing page and the card-grid feature list.

The dark theme is the same drawing inverted: ink-black film, pale lines, a lighter blue for contrast. It is not a second design. The dark theme follows `prefers-color-scheme` only; the page has no theme switch.

**Key Characteristics:**
- One sheet: a ruled frame (1.5px ink) around the whole page, closed by a title block.
- Two line weights: hairline (1px) for rows and leaders, full line (1.5px) for frames and heads.
- One reserved ink (blue) for path, focus, links and action.
- Archivo in sentence case for prose, headings and labels; Paper Mono only for literal text.
- Numbered parts in filled circles.
- No cards, no shadows, no rounded boxes.

## Colors
A cool, near-neutral drafting palette with one saturated blue ink.

### Primary
- **Path Blue** (#2350ff light, #6f8cff dark): the request path and its arrowhead in FIG. 1, dockerd, the vsock band, the focused part, link underlines, link hover, focus rings, text selection, the `$` prompt and the Copy button. The dark theme uses the lighter value for contrast on dark film. Text on blue is On Blue (#ffffff light, #0f1317 dark).

### Neutral
- **Drafting Paper** (#f3f4f1 / #0f1317): page ground.
- **Grid** (#e4e6e2 / #1a2026): the 24px background grid, drawn as 1px lines.
- **Film** (#ffffff / #161c22): faces of the drawn parts and code blocks.
- **Ink** (#15181c / #e6e8ea): text, frames, full lines, filled callout circles.
- **Muted Ink** (#4d535b / #a7aeb6): secondary text, notes, version values, code comments, the FIG. 1 brackets and the figure caption.
- **Hairline** (#9aa0a8 / #56606b): row rules, section rules, the dashed section axis, the drawing's center line.

### Named Rules
**The Reserved Ink Rule.** Blue marks only the path, the focused part, links and the primary action. If a blue element is none of these, it is wrong.

**The Inverted Sheet Rule.** The dark theme changes token values only. Layout, line weights and roles stay the same.

## Typography
**Display, label and body font:** Archivo (one self-hosted variable file, `site/static/fonts/archivo.woff2`, Latin subset, weights 100 to 900, 34 KB; fallback system-ui, sans-serif) for the wordmark, headings, labels, nav, buttons, title-block cells, figure labels and body text. The `--display` and `--text` tokens both hold this stack.

**Code font:** Paper Mono (one self-hosted variable file, `site/static/fonts/paper-mono.woff2`, Latin subset, weights 100 to 800, 31 KB, based on Geist Mono; fallback ui-monospace, Menlo, monospace) for code only: commands, paths, flags, versions and numbers. The `--mono` token holds this stack. Ligatures are off in `code` and `pre`.

This split is a decision (2027-01-01). Both files are SIL OFL 1.1 (`site/static/fonts/OFL.txt` names both), and `baseof.html` preloads both.

### Hierarchy
- **Wordmark** (700, clamp(60px, 8vw, 92px), 0.95, -0.035em): the hero name only.
- **Headline** (700, clamp(28px, 3.4vw, 38px), 1.1, -0.02em, balanced wrap): section h2, each with a 1.5px ink tick that reaches back to the section axis. Reference h1 uses 700 at clamp(40px, 5vw, 60px), -0.03em; reference h2 is 30px.
- **Title** (600, 21px, 1.2, -0.01em): major feature titles. Quick-start subheads and the command names in the reference list use 700 at 20px to 22px.
- **Label** (Archivo 500 to 700, 13px to 17px, line height 1, no tracking, sentence case): nav cells, the parts-list caption, table heads, minor feature titles (600, 15px), title-block cells, the Copy button (600, 14px), FIG. 1 callout labels (500, 17px), block labels (600, 14px) and brackets (600, 17px). A label names the row, table or cell it sits on.
- **Body** (400, 17px, 1.55): section text, max 58ch (notes also) with `text-wrap: pretty`. Archivo is narrow, so 58ch (the width of 58 zeros) holds about 75 characters of prose. **Body small** (15px) for notes, minor feature text and table cells; major feature text is 16px.
- **Code and values** (Paper Mono 400, 13px to 15px): code blocks at 14px/1.6, the install command at 15px, parts-list values at 13px muted, measured results at 15px and their versions at 13px muted; in FIG. 1, port numbers at 14px muted, the kernel edge text at 13px muted and the Terminal text at 13px. On reference pages, flag names in `<strong>` are Paper Mono 400 at 15px.
- **Inline code** (`code`): Paper Mono at 0.86em of the text around it (0.82em in the tagline), with the weight and color of that text. In the FIG. 1 legend and lanes table it is 13px in 14px text. In the feature list it is Ink, also in the muted minor entries. There is no global weight or color for code.

**The Sentence Case Rule.** All text is sentence case with no added letter-spacing. Only display sizes take negative tracking (wordmark -0.035em, h2 -0.02em, reference h1 -0.03em). Nothing is set in tracked capitals.

**The Mono Means Literal Rule.** Paper Mono is only for literal text: a command, path, flag, version or number that a user types or a machine reports. Never set prose, headings or labels in mono. In running text, mark a literal with the mono family only, not with a fill or a box.

## Layout
- The sheet: `.wrap` is max 1320px, centered, with a 1.5px ink border at both sides. The body shows a 24px grid.
- Hero: one column below 960px (drawing after the text), padding 32px 24px 0; two columns from 960px (1.1fr drawing, 1fr text), column gap 48px, padding 40px 40px 0. The drawing has no height cap. This is a decision (2027-01-01): readable labels win over showing the whole drawing in the first screen, so at 1440×900 the Mac is below the fold. Do not cap the drawing to the screen height. The text column is sticky only when the screen is also at least 820px tall.
- Spine: `main` has a 1px dashed hairline axis at 24px (40px from 960px). Sections hang off it, max 980px wide, padding 64px top and 56px bottom, with a hairline between sections.
- Features: the major entries form one row (4 columns from 1100px, 2 from 700px); the rest follow as a compact list (3 columns from 1100px, 2 from 700px). Size is rank.
- Breakpoints in use: widths 600px, 700px, 960px and 1100px; height 820px (sticky hero text).
- Gutters: 24px below 960px, 40px from 960px.

**The One Axis Rule.** Every section hangs off one vertical axis, the explode line of FIG. 1. Do not add a second column of content beside it.

## Elevation & Depth
The system is flat. There are no shadows. Depth exists only inside FIG. 1, as true isometric projection with film-filled faces over the grid. Hierarchy comes from line weight (1px versus 1.5px) and fill (ink-filled versus open circles).

**The No Lift Rule.** Nothing floats above the sheet. If an element needs emphasis, give it a full line or ink fill, never a shadow.

## Shapes
- Corners are square everywhere (0px): code blocks, buttons, nav cells, title-block cells.
- The only round forms are callout circles: filled ink circles for numbered parts (23px in the parts list, r 13 in the drawing).
- Rules: hairline 1px `--line` between rows; full 1.5px `--ink` for frames, section heads and major features; the section axis is 1px dashed; the drawing axis is a dash-dot center line (12 6 2 6).

## Components
**Top nav strip.** Ruled cells like a drawing border. Archivo 500, 15px, sentence case. Cells are separated by 1px ink. The home cell is 700, 21px. Hover fills the cell with ink and turns text to paper. At 600px and less the cells become a 4-column grid under the home cell, at 13px.

**Install command.** A 1.5px ink frame on film. The command at 15px wraps at spaces and after the host, so the full command stays visible. The blue Copy button sits flush at the right and stretches to full height. At 600px and less, the Copy button goes full width under the command (padding 12px).

**Code block.** Film ground, 1px ink border, 14px/1.6, padding 18px 20px. Comments are muted; the `$` prompt is blue and not selectable. The Copy button sits in the top-right corner (offset -1px to cover the border) and copies commands only.

**Copy button.** Blue fill, on-blue text, 600, 14px, label "Copy", square, padding 10px 16px. Hover inverts to ink fill with paper text. Focus uses the global 2px blue outline at 3px offset.

**Parts list.** A table with the caption "Parts list, FIG. 1" (700, 14px): a 1.5px ink rule under the caption, 1px hairline rows, a numbered callout, the part name, and a right-aligned muted 13px value. Hovering a row turns its number blue and draws its part in FIG. 1 in blue (stroke 2.8).

**Feature list.** Two definition lists. Major entries (the first row): 1.5px ink top rule, 600 21px title, ink 16px body of one sentence. The rest: 1px hairline top rule, 600 15px title, one muted 15px line of detail. No letters, icons or part references: the lane table under FIG. 1 links the parts to what they do.

**Measured table.** Column heads in 700, 13px, over a 1.5px ink rule; hairline rows; the result at 15px, the version at 13px muted. Below 700px each row becomes a two-column grid without the head.

**Title block.** Ruled cells at the end of the hero and in the footer: 500, 13px to 14px, sentence case. A linked cell has ink fill and paper text; hover turns it blue. The footer block names the project (700, 24px), the sentence, the licence and "Sheet 1 of 1".

**FIG. 1 (signature).** An inline SVG exploded drawing in true isometric: every plate has the same 2:0.9 width-to-depth ratio. Parts are film-faced and stroked 1.4px ink (the agent plate 2.6px). The laptop follows a 13-inch MacBook Air: base 300 × 212 units, lid 300 × 200 with rounded top corners, and a 16:10 display (282 × 176) with a filled ink notch and a macOS menu-bar hairline. On the display, a Terminal window with three window-button circles shows the shell at 13px (`docker run`, `dockma shell` and the `dockma:~#` prompt with a cursor, the `$` in blue). The base has a function row, four rows of keys and a bottom row with a wide space bar (0.8px hairline keycaps), a 116 × 72 trackpad and a thumb scoop at the front edge. Two muted brackets (1.2px, labels 600 17px) at the left name "Linux VM" and "macOS". All numbered callouts (filled ink circles, r 13, with 1px ink leaders and 500 17px labels) sit on the right. Parts 2 to 6 show function, not abstract plates. Each layer is a plate that carries three labelled blocks (100 × 22 units, 24 high; 600 14px labels on the blocks' front faces, right faces shaded with the grid tone), one per lane: shell, Docker and ports. dockmad holds shell.sock, docker.sock and localhost; vsock is three dashed lanes marked with their ports (1027, 1024, 1026, 14px); the agent holds shell, relay and ports; the kernel plate (its front edge printed with virtiofs · vsock · nftables at 13px) carries sh, dockerd and docker-proxy, and an alpine container behind dockerd. The kernel plate keeps its original spacing below the agent (`K = 178` in the script). `scripts/site-drawing.py` calculates this geometry; change its constants and run it again, do not edit the generated paths by hand. The request path is blue: the blocks on it are stroked blue, and a 2.6px blue line goes from the end of the docker run line on the screen up the middle lane. It passes under each plate and comes out of the block on top, with an arrowhead in each gap, and a last arrow goes from dockerd to the container. A figcaption under the drawing holds the legend (a 28px blue key line and one sentence, 14px muted) and a lanes table (shell, Docker, ports across dockmad, vsock, agent and guest; 14px ink with muted column heads, 600 row heads, 1px hairline rows, cell padding 5px 16px 5px 0; the Docker row in blue). Code in the legend and the table is Paper Mono at 13px. The table sits in a box that scrolls sideways when the screen is too narrow for its five columns (320px); the box takes keyboard focus and has the label "Lanes". Its text stays 14px (code 13px) at every width. The table is the text form of the block labels, which are hidden at 600px and less, where they would render at about 6px. The SVG's title describes the layers, the lanes and the blue path. In the hero, the drawing takes its full column width (1.1fr against 1fr) with no height cap, and the text column is sticky when the screen is at least 820px tall (on a shorter screen a sticky column would hide its own end). On load, the parts slide apart along the axis (0.9s, cubic-bezier(0.16, 1, 0.3, 1)) and the path, leaders and callouts fade in after 0.7s. With reduced motion, nothing moves. At 600px and less the callout labels, block labels, port numbers and kernel edge text hide. At 600px and less the callouts grow (r 24, numbers 26px) and the bracket labels grow to 30px.

## Do's and Don'ts
### Do:
- **Do** use Path Blue (#2350ff, #6f8cff dark) only for the request path, the focused part, links, focus and the primary action.
- **Do** separate rows with 1px hairlines (#9aa0a8) and frames with 1.5px ink (#15181c).
- **Do** number parts in filled ink circles.
- **Do** set prose, headings and labels in Archivo, in sentence case.
- **Do** mark inline commands, paths, flags, versions and values with Paper Mono only.
- **Do** give every measured number its version and its source.
- **Do** hang new sections off the one dashed axis, max 980px wide.
- **Do** keep the one load motion inside `prefers-reduced-motion: no-preference`.

### Don't:
- **Don't** use cards, shadows or rounded boxes.
- **Don't** add a second accent color or use blue for decoration.
- **Don't** use the Docker logo or any Apple mark.
- **Don't** set prose, headings or labels in mono, set text in uppercase with letter-spacing, or add a third or condensed family.
- **Don't** put a kicker or eyebrow line above a heading.
- **Don't** make hover the only way to reach information.
