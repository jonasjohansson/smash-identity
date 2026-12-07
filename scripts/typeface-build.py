"""Builds the SMASH typeface from its Glyphs file, the master, and hands the site its copy.

  python scripts/typeface-build.py [--no-site]

From typeface/SMASH.glyphs it makes:
  typeface/SMASH-VF.ttf       the variable font (fontmake), without the vertical tables fontmake adds
                              (vhea, vmtx, VVAR: the face is never set vertically)
  typeface/SMASH-sources.zip  its 18 masters as UFOs, their designspace and the Glyphs file (glyphs2ufo),
                              the files in a fixed order and date, so the zip changes only when they do
and copies the font to the site's repo beside this one (web/src/typeface/SMASH-VF.ttf), where every project's
title is set in it. Commit and push both repos: this page links all three files, the site serves the font.

Needs fontmake (it brings glyphsLib and fontTools), numpy and uharfbuzz, in a Python of its own (.venv, git-ignored):
  uv venv .venv && VIRTUAL_ENV=.venv uv pip install fontmake skia-pathops numpy uharfbuzz
  .venv/bin/python scripts/typeface-build.py
Without numpy and uharfbuzz fontmake still builds, but its GPOS and GSUB come out unlike the font's (checked
2026-12-07); with them the build matches the font to the byte, but for its date.
"""

import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # this repo
TYPEFACE = ROOT / 'typeface'
GLYPHS = TYPEFACE / 'SMASH.glyphs'
# The site's repo, beside this one: smash.studio, or smash as cloned before the rename.
SITE = next((p for p in (ROOT.parent / 'smash.studio', ROOT.parent / 'smash') if (p / 'web').is_dir()), None)


def build_font(tmp):
    built = tmp / 'built-VF.ttf'
    subprocess.run([sys.executable, '-m', 'fontmake', '-g', str(GLYPHS), '-o', 'variable',
                    '--output-path', str(built)], cwd=tmp, check=True)
    from fontTools.ttLib import TTFont  # here, so a Python without it hears what to install
    font = TTFont(built)
    for tag in ('vhea', 'vmtx', 'VVAR'):
        if tag in font:
            del font[tag]
    out = TYPEFACE / 'SMASH-VF.ttf'
    font.save(out)
    return out


def build_sources(tmp):
    src = tmp / 'SMASH-sources'
    src.mkdir()
    subprocess.run([sys.executable, '-m', 'glyphsLib', 'glyphs2ufo', str(GLYPHS), '-m', '.',
                    '--designspace-path', 'SMASH.designspace'], cwd=src, check=True)
    shutil.copy2(GLYPHS, src / GLYPHS.name)
    out = TYPEFACE / 'SMASH-sources.zip'
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in src.rglob('*') if p.is_file()):
            info = zipfile.ZipInfo(f.relative_to(src).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, f.read_bytes())
    return out


def main():
    for module in ('fontmake', 'numpy', 'uharfbuzz'):
        try:
            __import__(module)
        except ImportError:
            sys.exit(f'{module} is missing from this Python; see the top of this script.')
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        font = build_font(tmp)
        print(f'{font.relative_to(ROOT)}  {font.stat().st_size // 1024} KB')
        sources = build_sources(tmp)
        print(f'{sources.relative_to(ROOT)}  {sources.stat().st_size // 1024} KB')
    if '--no-site' in sys.argv:
        return
    if not SITE:
        sys.exit("The site's repo isn't beside this one; copy typeface/SMASH-VF.ttf to its web/src/typeface/ by hand.")
    dest = SITE / 'web' / 'src' / 'typeface' / 'SMASH-VF.ttf'
    shutil.copy2(font, dest)
    print(f'copied to {dest}')


if __name__ == '__main__':
    main()
