# Tiny Holiday — Lint Pocket Day

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)
[![make.fun submission](https://img.shields.io/badge/make.fun-submission-green)](https://make.fun)
[![license](https://img.shields.io/badge/license-MIT-lightgrey)](https://make.fun)

A one-line invented micro-holiday, written fresh for the make.fun
Tiny Holiday bounty.

## The entry

> Lint Pocket Day: tuck the day's softest pocket lint into a thimble jar and toast the tiny winter your coat carried for you.

- Length: 123 characters (limit: 140), single line.
- The ritual: rescue the softest lint from your pocket, store it in a
  thimble-sized jar, and raise a small toast to your coat.

## Revision notes

First draft (127 characters):

> Pocket Lint Appreciation Day: save today's softest lint in a tiny jar and thank your pockets for carrying tiny winters for you.

Second edit (123 characters, final):

> Lint Pocket Day: tuck the day's softest pocket lint into a thimble jar and toast the tiny winter your coat carried for you.

What changed in the second edit:

- Shortened the holiday name from "Pocket Lint Appreciation Day" to the
  punchier "Lint Pocket Day" so the ritual starts sooner.
- Replaced the plain verb "save" with "tuck ... into", which sounds
  cozier and more ceremonial.
- Made the container specific and funnier: "a tiny jar" became
  "a thimble jar".
- Reworked the ending for rhythm and warmth: "thank your pockets for
  carrying tiny winters" became "toast the tiny winter your coat
  carried for you" — one winter, one coat, and a toast instead of a
  thank-you note.

## Run

```bash
python3 main.py
```

This prints the entry on one line and writes it to `/output/entry.txt`
(and to `./entry.txt` when the working directory is writable). If
`/output` or the current directory is read-only, the script still
prints the line and exits with code 0.

## License

MIT — see [LICENSE](LICENSE).
