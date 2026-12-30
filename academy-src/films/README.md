# The films of the Academy

One film for each finished lesson, two to three minutes, 1920 by 1080, 24 pictures a second.

| File | What it does |
|---|---|
| `scripts.py`, `scripts3.py`, `scripts4.py`, `scripts5.py`, `scripts6.py`, `scripts7.py`, `scripts8.py`, `scripts9.py`, `scripts10.py`, `scripts11.py`, `scripts12.py`, `scripts13.py`, `scripts14.py`, `scripts15.py`, `scripts16.py`, `scripts17.py` | the words of all films, sentence by sentence |
| `voice.py` | reads them with the computer voice Kokoro (Apache 2.0) |
| `three.py`, `three2.py`, `three3.py`, `three4.py`, `three5.py`, `three6.py`, `three7.py`, `three8.py`, `three9.py`, `three10.py`, `three11.py`, `three12.py`, `three13.py`, `three14.py`, `three15.py`, `three16.py`, `three17.py` | the 3D scenes, in Blender (`pip install bpy`) |
| `tx.py`, `tx7.py`, `marstx.py` | pictures that are put on 3D things: the layers of a photograph, the Earth (land from Natural Earth, public domain), the corona of the Sun, an X-ray picture, an invented Mars |
| `tex.py` | the formulas, with KaTeX |
| `kit.py` | drawing, timing from the voice, end card, encoding |
| `films.py`, `films2.py`, `films3.py`, `films4.py`, `films5.py`, `films6.py`, `films7.py`, `films8.py`, `films9.py`, `films10.py`, `films11.py`, `films12.py`, `films13.py`, `films14.py`, `films15.py`, `films16.py`, `films17.py` | the pictures of the first nine, the second nine, the five foundation films and the later films, five in each file |
| `samp.py`, `fine.py`, `music.py` | a different score for each film, played with recorded instruments from VSCO 2 Community Edition (CC0). `samp.py` and `fine.py` measure the pitch of every recording first |
| `go.py`, `export.py` | render, join, add the sound, write captions, poster and `../data/films.json` |

The finished films are kept in their own repository, [`datawise-films`](https://github.com/sahiljangra12/datawise-films), and are served from `https://sahillab.com/datawise-films/video/`. GitHub Pages allows 1 GB for each site, and this one was close to it. Since 30 December 2026 it is nearly full, too, so newer films lie in `assets/video/` of this site after all. They are marked with `own` in `films.json`, and `size.py` stops everything above 900 MB. Captions, posters and transcripts stay here. Order of work for a new film: push the film and `SHA256SUMS` to `datawise-films` first, then propose the lesson page. `datawise-films` has the same 1 GB limit.

The programs expect to run in a working folder of their own, outside the site, together with the voice model, the instrument recordings and the fonts. These are not kept here because of their size. Paths at the top of the files may have to be changed.

Rules: every number comes from the lesson. 3D scenes are drawings and are called so. The voice is a computer voice and is called so. A film is shown on the page only if its file is the recorded one (`validate.py` checks the checksum, the length, the captions and the transcript).
