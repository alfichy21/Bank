# NCC Neo home v22

Static HTML prototype of the NCC Neo banking app home screen, with Fund Transfer, Scan & Pay, Bill Payment and Add Money flows.

- `mtb-neo-home-v22.html` is the prototype; `index.html` redirects to it.
- `assets/home` and `assets/bill` hold the images it loads.
- No build step: serve the folder with any static host (GitHub Pages, Netlify, `npx serve`).

## Single-file copy

`ncc-neo-home-v22-standalone.html` has every image embedded, so it works on its own (email, AirDrop, a single upload). Fonts and icons still load from Google Fonts and jsDelivr, so it needs internet for those.
After changing v22, rebuild it with `python3 build-standalone.py`.
