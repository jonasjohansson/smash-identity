# claude.md

## Context

This repository is the SMASH identity page, live at https://identity.smash.studio (GitHub Pages from `main`, the
repo's root; a push deploys it). It is public: no client papers, budgets, unreleased work or private notes in it.
The site is its own repo, `jonasjohansson/smash.studio` (cloned beside this one), live at https://smash.studio.

- The page sits at the root (`index.html`, `identity.js` and the modules beside them); `README.md` says what each is.
- What the page shares with the site (the mark's code `/js/mark.js`, the lock `/js/lock.js`, the fonts, the logo) it
  loads from https://smash.studio: change those in the site's repo, never copy them here.
- The SMASH typeface is made here (Jonas, 2026-12-07): `typeface/SMASH.glyphs` is the master. After a change to it,
  run the build yourself (Jonas, 2026-12-07: "you can do it"): `.venv/bin/python scripts/typeface-build.py` builds
  the font and the sources zip and copies the font to the site's repo (`web/src/typeface/SMASH-VF.ttf`, every
  project's title); check the titles, then commit and push both. No `.venv` on this machine: the script's top says
  how to make one.
- `files/`: the identity as files (the marks for Illustrator, the typography samples, the kit). `scripts/` makes them.
- `npm test`; `npm run serve` serves the page on port 8765 (the lock stays off on localhost).
- Push finished work without asking (Jonas, 2026-12-06: "always live"); pull before working and before committing.
- Log work with `$SKYNET/scripts/cli/skynet log <hours> smash "<what>"`.

Brand, as decided:

- The original mark stays, unchanged. What it says and how a version is judged: `files/brief.md`.
- Black and white; the mark's live version carries the variation. Slant and its best-of are folded on the page.
- Titles and headings in Druk (licensed); Anton its stand-in where Druk can't go. Project titles over their heroes
  in the studio's own SMASH typeface. The body face Neue Montreal; the longer texts in Season Mix.
- Colour: SMASH yellow the accent, on the warm brown ground `#251a12`; the hyper accents in the Colour section.
