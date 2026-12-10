# card-gallery

Turn a folder of card images into one numbered HTML contact sheet — so a single card
can be pointed at ("fix card 3") instead of described.

![contact sheet demo](docs/demo.png)

**Live demo** — https://dltpwls404-collab.github.io/card-gallery/ (8 placeholder cards,
made with the same command as everything else: `python3 make_gallery.py docs`)

When a pipeline renders a deck of 10–20 cards (card news, story slides, thumbnails),
reviewing them means opening files one by one, and asking for a fix means describing
"the one with the moon on it". This puts the whole deck on one page with a number on
every card, and the number becomes the way to refer to it.

## What it does

- **Decks** — every subfolder of the target folder becomes a section; loose images in
  the folder itself become a single deck
- **Number badges** — each card gets a red badge and `3. filename.png` caption, so a
  number is stable across a review thread
- **Natural sort** — `card_2` comes before `card_10`
- **Click to open** the full-size original
- **No dependencies** — one standard-library Python file, one self-contained HTML output

## Usage

```bash
python3 make_gallery.py <image-folder> [--out path/index.html] [--title "Deck review"] [--open]
```

Examples:

```bash
# board next to the cards: <folder>/index-gallery.html
python3 make_gallery.py out/cards

# write it somewhere else and open it
python3 make_gallery.py out/cards --out review/index.html --open

# with a title in the header
python3 make_gallery.py out/cards --title "2027 New Year deck · v3"
```

Input layout — both work:

```
out/cards/                 out/cards/
  index-gallery.html         group_a/01.png …
  card_01.png …              group_b/01.png …
```

The output is a single HTML file that references the images by relative path, so keep
it inside (or beside) the image folder.

Then a review reads like this:

> 3번 카드 고쳐줘 — the headline is cut at the right edge.
> 7 is fine, 8 needs the logo lower.

## Where it fits

```
generate → render cards → [ card-gallery board ] → review / fix by number → publish
```

It is deliberately read-only: it never touches the images, so it can be regenerated
after every render pass and kept as the record of what was reviewed.

## Interface notes

The board's own labels are in Korean (deck count, the footer hint) because it was
built for a Korean-language publishing workflow; `--title` sets the heading, and
everything else is a number and a filename.

## Requirements

- Python 3.8+
- Pillow is **not** needed — only the standard library

## License

MIT — see [LICENSE](LICENSE).
