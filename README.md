# SALUS website

A plain, fast static site: one HTML page, one CSS file, one small JS file. No build step and no frameworks.

## Files
- `index.html`: all page content
- `styles.css`: colours and layout (brand colours are at the top)
- `script.js`: mobile menu, copy-email button, footer year
- `assets/`: logo, favicon, social preview image

## Look (v3, Dec 2026)
Matches the app's living-garden design: violet night sky for the hero, garden, Mind and contact; calm paper-light for the rest. Font: Anek Latin. Colours are at the top of styles.css. `index.html` is generated from `index.tpl.html` by `build.py` (run `python build.py` after editing the template), or edit `index.html` directly.

## Run it on your computer (Cursor)
Option A: right-click `index.html` → **Open with Live Server** (install the "Live Server" extension first).
Option B: in Cursor's terminal, type `npx serve .` and open the link it shows.

## Put it online for free
- **Netlify Drop**: go to app.netlify.com/drop and drag this folder in.
- **Vercel**: push the folder to GitHub, then Import Project at vercel.com (Framework: Other, no build command).
