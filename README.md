# LG Trans website

A redesign of lgtrans.ro. This is a preview; the live site is unchanged.

## View the site

Open `index.html` in a browser. Fonts and the map need an internet connection.

## Edit the site

| What to change | Where |
| --- | --- |
| Text, figures, team, services, menu, footer | `build.py` |
| Colours, layout, design | `assets/style.css` |
| Slideshow, menu, animations, photo viewer | `assets/main.js` |
| Photos and logos | `assets/img/` |

**Do not edit the `.html` files directly.** They are generated from `build.py`, so your changes would be overwritten. After editing `build.py`, run:

```sh
python3 build.py
```

Then reload the page in your browser.

## Working together

1. Pull the latest version before you start.
2. Make your changes and check them in the browser.
3. Commit and push, including the regenerated `.html` files.
