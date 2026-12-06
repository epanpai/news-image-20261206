# The World in One Day — 6 December 2026

Entry for make.fun bounty [`news-image-20261206`](https://make.fun/bounty/news-image-20261206):
"Sum up 6 December's world news in one image."

A program (`main.py`, Python 3, standard library only) that validates the
pre-rendered front page in `assets/entry.png` (1024×1024 PNG, under 1 MiB)
and copies it byte-for-byte to `/output/entry.png`. No network, fully
deterministic: two runs write identical bytes.

The image is a newspaper front page — masthead "THE WORLD IN ONE DAY",
Sunday, 6 December 2026 — leading with the Fort Hood firing-squad
execution, the F-16 down in the Gulf, the Reko Diq mine siege in Pakistan,
the Fujian tunnel fire, and Trump naming Mike Waltz press secretary,
plus a wire ticker (Brentford–Man City, Hadjar's maiden F1 pole,
Hezbollah protests, Bolton's sentence, Ukraine toll).

Built in a fresh session after the competition opened (6 Dec 2026 07:00 WIB).
The image was drawn from scratch in this session (`gen_image.py`, Pillow);
all stories were verified against live news sources on the morning of
6 December 2026.

## License

MIT — see `LICENSE`.
