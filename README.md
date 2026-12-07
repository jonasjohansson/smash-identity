# SMASH identity

The SMASH identity: the marks, the live mark, the SMASH typeface's section, the sequence, the type, the colour and
the kit, at [identity.smash.studio](https://identity.smash.studio) (GitHub Pages from this repo's root, `main`; a
push deploys it). It moved here from the site's repo, [smash.studio](https://github.com/jonasjohansson/smash.studio),
on 2026-12-06 (Jonas); the site's `/identity/` addresses send visitors here.

What it shares with the site it loads from [smash.studio](https://smash.studio), so there is one of each: the mark's
code (`/js/mark.js`), the password lock (`/js/lock.js`), the fonts (`/fonts/`) and the logo
(`/brand/smash-logo.svg`). The site's pages send them with `Access-Control-Allow-Origin: *`, so modules and
fonts load from here. A change to one of them is made in the site's repo and reaches this page once the site deploys.

- The page: `index.html` and the modules beside it, at the root; `sequence/` the sequence's own page
  (`/sequence/`). Only the identity as decided (2026-12-06, Jonas: "more cleanly the latest identity"): the other
  rounds' directions and explorations (Struck, Settled, the illusions, the shapes, the sculpture, the deck) and
  CM.SUPPLY's material were taken out; they are in the git history. Slant and Mapping are folded until Jonas decides.
- `files/`: the identity as files: the marks exported for Illustrator, the typography samples, the kit's cards,
  the references, and `brief.md` (what the mark says, how a version is judged).
- `scripts/`: what makes those files (Python with Playwright, and Blender for the renders). `identity-serve.py`
  serves this repo on port 8765 (`npm run serve`); the rest start it when they need it. The two that read the
  site's own files (`identity-metal.py`, `identity-stencil.mjs`) find its repo beside this one.
- `test/`: `npm test`.

## The page

A page for the SMASH identity, in black and white: each section is its name and its marks, with
no copy and no number (2026-10-01), in Neue Montreal (the site's own): a section's title small.
At the top, a bar fixed the full width (2026-10-14): every section's name, the one on screen lit, a click taking the
page there and opening it if it is folded (`sectionNav` in `identity.js`).

The marks are drawn on a grid of 4 (2026-09-30, Jonas: every version of the mark on one grid, tightened): a bar 32
and a slot 20 (8 : 5), a pitch 52, the block 552 × 472 (the trace measured 550 × 471, a 51.78 pitch and stems of
31.78; `js/mark.js` and the site draw it on the grid too), the crossbars a pitch apart round the middle (236), the
closed ends' centres a pitch in; the S M 240 × 136, the modular mark's bands 32. `grid.js` previews it on the marks
themselves: the Grid button (bottom left) or G shows each still's grid in its own drawing (a slot after every bar on
across the artboard, the bands, the mark's box, where a lockup's type starts, a pitch after the mark, and every circle
its curves come from, with its centre), the motion's over the stage, and the modular mark's own grid and circles.
The exports never carry it. The Pixel button beside it, or P (Shift P back), draws every mark's curves in pixels
instead of round (Jonas, 2026-09-30): pixels of 4, the grid itself, where every point of the mark falls on the grid,
the closed ends step in once and the bends take three steps; or pixels of 10, half a slot: square ends and one pixel
off each bend. Each curve is sampled at its pixels' centres (`pixelate` in `directions/original/geometry.js`, which
also draws the favicons, on whole pixels). The stills, the motion and its MP4, and the marks in Typography and Colour
(all but the modular one) follow it; the grid then shows the circles the pixels were sampled from.

- `index.html` and `identity.js`: the page. Chapters come from `directions/<slug>.js` (the
  slugs are listed in `directions.js`), and the tools come from the `EXTRAS` list in
  `identity.js`. `?d=<slug>` shows one alone, `?t=0.5` seeks every motion to t = 0.5 and pauses
  it (for screenshots), and `?feedback` adds a rating and comment for each section.
- `directions/original.js`: the mark, the S M symbol, the S alone (as in the S M, on its side, and drawn out by a
  pitch to a square, 136 × 136, its slots still a bar in from either side), the favicons, the lockups and the motion.
  Every still takes `{ pixel }`, and `frame()` too.
- `modular.js`: the modular mark. The symbol is the S M or the S alone, and it can be turned. Its grid view also shows the circles its curves are
  drawn from (each bend's, each round end's), dashed, with their centres, in the construction's pink.
- `lab.js`: the parametric mark (the site's `/js/mark.js`), live, in 2D or 3D (`extrude.js`), with each
  letter's own measures.
- `mapping.js`: a mapping grid for warping the mark. Folded at the very bottom, under the colour, since 2026-09-30
  (Jonas: not so important any more): one line, its module loaded only when it is opened.
- `type.js` (after the sequence, folded to a line since 2026-10-14, loaded when opened): the site's own type. Druk for titles, always in capitals (Jonas, 2026-10-01: "i think
  druk is great"; 2026-10-03: "go with druk"; licensed, 2026-12-06: "we have it all"), its Heavy from the trial's outlines (the finished,
  kerned drawing), what they lack from the licensed web build of Druk Heavy, Å Ä Ö from Anton ("Druk Fill" in `main.css`
  and `identity.css`); Anton beside it, Druk's stand-in where Druk can't go (Google Slides and Docs); Neue Montreal for
  labels, captions and small text; Season Mix for what tells a project, its lead and its story (Jonas, 2026-10-01,
  after the site had tried Neue Montreal there: "i think we prefer the season mix"). Type
  specimens, then compositions with the marks, as Jonas asked: a sheet per face (a word with its measures drawn across
  it, read from the font files; its characters; who made it and its licence) and the scale, as on the site at 1440 px
  (the project's title in the SMASH typeface, fitted as `main.js` fits it: `fitTitle` here; a heading in Druk; the lead,
  story and credits in Season Mix; small text and labels in Neue Montreal); five
  compositions, each
  with another version of the mark (400 for Sala with the S on its side, three words with the square S, Dome
  Conductor's lead with the modular mark, Jagad with the wordmark in pixels of 10, a spread for Vi kommer i fred with
  the S alone); and, folded, the type in use (a project's page, posters, business cards, a profile picture and a
  post, a slide, an end card). Only SMASH's own work, the projects the site lists (`smash: true`), in their own
  words. Each piece is sized in its own width (container units), so it scales as a picture. A colour switch (black
  and white, or an accent on the earth ground, as the Colour section), kept in this browser.
  `python3 scripts/identity-samples.py [treatment ...]` renders every piece as a JPEG and all of them as a PDF,
  black and white and yellow by default, in `samples/` (served at `/samples/` and linked from the section;
  a direct link to a file skips the site's password).
- `typeface/`: the SMASH typeface, made here since 2026-12-07 (it came from the site's repo with its history). Its Glyphs
  file, `SMASH.glyphs`, is the master: 18 masters on five axes, its joins and its kerning. `.venv/bin/python
  scripts/typeface-build.py` (the script's top says how to make the `.venv`) builds from it the variable font,
  `SMASH-VF.ttf`, and its sources as UFOs, `SMASH-sources.zip`, and copies the font to the site's repo beside this
  one, which sets every project's title in it (`web/src/typeface/SMASH-VF.ttf`, at smash.studio/typeface/). Commit
  and push both repos. `og.svg` is the face's old sharing picture, used nowhere now.
- `typeface.js` (after the live mark): SMASH's own typeface (`typeface/`), first for very special occasions
  (Jonas, 2026-10-01), since 2026-12-06 every project's title over its picture; a section of its own: a line to set in it
  with its five axes (weight, width, crossbar, roundness, height; "The mark's" puts them back) and its switches
  (alternates, joins), the sliders tied to the live mark's both ways; its letters and its stylistic set; its specimen;
  its axes each at its least, the mark's and its most; three project titles as the site sets them (Resonance, Sala
  Hjärtslag, Vi kommer i fred: one height across the page's width, each with its width and height); and three occasions: the wordmark beside SMASH typed in the face
  at its defaults (the face is the mark's letters), 400 for Sala at its widest, Jagad at its widest and tallest. It
  borrows the type section's pieces and styles.
- `colour.js` (at the very bottom, after the sequence): the one section in colour, on Jonas's idea of hyper colours,
  raised, on a grounded, earthed ground. Hyper: seven accents round the wheel (Acid, Yellow, Orange, Red, Pink,
  Violet, Sky), each with three darker steps (the hue kept, the lightness at 80, 62 and 44 % of the base in OKLCH).
  Earth: the brown ground, black and the type. Every swatch has its WCAG contrast (white and black type on it, it on
  the ground, worked out from the hex). Then the marks (original, modular, S M, and the S alone three ways, on one
  scale) in black and white; the
  dark steps as grounds under white; and each mark in every accent: on the ground (the original on its Dark 3 too),
  and in ground or type on the accent.
- `kit.js` (after the colour; Jonas, 2026-10-14, after CM.SUPPLY's mockups: "a communication kit"): what the studio
  hands out and sends, at its real size. Business cards, 85 × 55 mm, measured in their own millimetres: one front
  (the wordmark, 31 mm high, in the middle) and a back for each of the team (the S M, the name and email, the site),
  in black and white or an accent, as Typography's switch. Email signatures for each, a table with inline styles
  that copies as HTML; its S M is `kit/smash-sm.png`, linked from the live site (mail drops SVG).
  `python3 scripts/identity-kit.py [treatment ...]` prints the cards as vector PDFs, front and back, 91 × 61 mm
  (3 mm of bleed), into `files/kit/`.
- `directions/slant.js` (the chapter after the typeface; 2026-10-11, after CM.SUPPLY's round 4): the original with its
  curves cut, every measure a control, its presets round by round. Folded to a line since 2026-12-06, the original mark
  being decided (Jonas): its chapter is drawn the first time it is opened (`FOLDED` in `directions.js`), whole alone at
  `?d=slant`.
- `slant-best.js` (its own section at the bottom of the page, folded with Slant since 2026-12-06; Jonas, 2026-10-14: "like a best-of"): Slant's best presets side by
  side, each its wordmark and Down, drawn by the chapter from its defaults (`drawWith`, so the chapter's own controls
  stay as they are), every one with its S level (`LEVEL`: whole, no blade; Jonas did not like the S split along a
  diagonal), each card only its name (the chapter opens a preset level with `?s=level`). One colour switch for them all, from the palette: Ink,
  Paper, Earth (the type on the brown ground) or a hyper colour on the ground, and Flip; kept in this browser.
- `sequence/`: a page of its own (`/sequence/`), and a section on this page: the logo, square, taken down
  one move at a time to the modular mark, the S M, the S, the ! (the S's stem over its corner square) and that square
  (the module); then, that square being the logo's block seen close, the logo writes itself back through it as its
  slots open, left to right. Eight bars at 120 a minute; every move lands its hit on a sixteenth, with its own easing
  and its own sound (`sound.js`: synthesised, one key, a room, a compressor and a limiter; the reveal plays a rising
  arpeggio, a note per slot column). `engine.js` is the sequence itself, `player.js` keeps it in time on a screen
  (the drawing, the sound, the MP4), `sequence.js` is its page and `section.js` its section here. On its page, space
  pauses, the arrows step, i inverts, s turns the sound on, p (or `?punchy`) plays the punchier version (`?calm` the
  slow one); `?at=0`–`6` holds a state, `?t=` seeks, `?paper` starts black on white. b (or `?pulse`) plays it on the
  pulse (`pulse.js`), after a reference of blocks tumbling and restacking: the same story in 23 hits on the beat, each
  one the mark itself changing (the camera only moves with a change), a whip into it (0.2 s, fastest at the end), a
  landing on it, a settle a touch past its mark and back (0.28 s), and a smear through the fast frames (8 to 32 moments across a fortieth of a second, added up, a
  blur joining the fastest); a beat with nothing to change holds still. `pulse.js` exports what `engine.js` does, so
  the player and the MP4 take either one; there `?at=` holds a beat (0–31). On this page, the section's Pulse button
  swaps between the two (and its Full screen link follows). Tests: `npm test`.
- MP4s (`video.js`): the chapters' motions and the sequence each have a download button (MP4) that makes one loop of
  it right there: 1600 × 1200 for Dribbble, shift-click for 1920 × 1080, alt-click for 1080 × 1080, or `?size=WxH`;
  the sequence in the version and colours on screen, with its sound. Every frame is drawn at its time (not recorded
  off the screen), H.264 at a constant quality through WebCodecs, the sound rendered offline, folded so it loops
  without a seam and placed to the sample, mp4-muxer.

The module contract: a chapter exports `info`, plus `wordmark`, `symbol`, `lockup` and `favicon`
(SVG strings in `currentColor`, plain vector), and `motion(el)`, which returns a timeline whose
`seek(t)` depends on t alone; for its MP4, `frame(ctx, w, h, t)` draws the motion at t on any canvas, and
`duration` is its loop in seconds. A tool exports its HTML and `mount(section, { panel, settings })`,
which returns `{ ready, pause, resume, destroy, snapshot }`.

Licensed fonts are kept out of git (`.gitignore`: `directions/*/fonts/`).
