# Tennis Pulse

Landing page for a fictional tennis club. Single self-contained `index.html` — every
font and photo is inlined, so it runs from `file://`, any static host, or GitHub Pages
with no build step and no network requests.

## Run it

```bash
python3 -m http.server 8080
# http://localhost:8080
```

## Sections

Hero · Courts · Pro Shop · Plans · Member stories · Gallery · Contact

## What's interactive

- Plan accordion — one open at a time, `aria-expanded` kept in sync
- Gallery lightbox — click a photo, arrow keys or on-screen arrows to move,
  `Esc` to close, focus trapped while open, wraps at both ends
- Mobile menu, scroll-spy nav highlighting
- Newsletter field with inline validation

## Editing

Source lives in `src/`; the root `index.html` is generated.

```
src/template.html      markup + styles, with __IMG_*__ / __F_*__ placeholders
src/img/*.webp         photography, pre-cropped to each slot's aspect ratio
src/fonts/*.woff2      Archivo (display) + Onest (text), latin subsets
src/build.py           inlines everything -> index.html
src/prep-images.py     regenerates src/img from full-resolution originals
src/prep-gallery.py    regenerates the gallery crops
```

Edit `src/template.html`, then:

```bash
python3 src/build.py
```

To swap a photo, drop a replacement into `src/img/` under the same name and rebuild.
Every image slot is `object-fit: cover`, so any aspect ratio works.

## Layout notes

Built at a 1440px design width; the shell caps at 1359px and the hero runs wider at
1394px. Verified with no horizontal overflow from 500px to 1920px.

## Credits

Photography from [Pexels](https://www.pexels.com) — Gera Cejas, RDNE Stock Project,
cottonbro studio, Julia Kuzenkov, Ridwan Nugraha, Edward Eyer.
Type: [Archivo](https://fonts.google.com/specimen/Archivo) and
[Onest](https://fonts.google.com/specimen/Onest), both SIL Open Font License.
