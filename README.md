# LG Trans website

A redesign of lgtrans.ro. This is a preview; the live site is unchanged.

Preview: https://acalugar10.github.io/LG-TRANS-SITE/

## View the site

Open `index.html` in a browser. Fonts and the map need an internet connection.

## Edit the site

| What to change | Where |
| --- | --- |
| Text, figures, team, services, menu, footer (Romanian and English) | `build.py` |
| Quote email and WhatsApp number (`QUOTE_EMAIL`, `WHATSAPP_NUMBER`) | top of `build.py` |
| Application email and open jobs (`APPLICATION_EMAIL`, `OPEN_JOBS`; hidden while empty) | top of `build.py` |
| Goods, silo sizes, truck brands, electric trucks owned (hidden while empty) | top of `build.py` |
| Colours, layout, design | `assets/style.css` |
| Slideshow, menu, animations, photo viewer, forms | `assets/main.js` |
| Photos and logos | `assets/img/` |

The Romanian pages are in the main folder and the English ones in `en/`. Both use the same layout. In `build.py` each text is written in both languages, `say("Servicii", "Services")`: when you change one, change the other too.

**Do not edit the `.html` files directly.** They are generated from `build.py`, so your changes would be overwritten. After editing `build.py`, run:

```sh
python3 build.py
```

Then reload the page in your browser.

## Working together

1. Pull the latest version before you start.
2. Make your changes and check them in the browser.
3. Commit, including the regenerated `.html` files.
4. Push to both branches; the preview is served from `gh-pages`:

```sh
git push origin main main:gh-pages
```
