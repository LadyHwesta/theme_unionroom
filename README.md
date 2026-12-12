# Union Room Theme

The website theme for unions hosted on Union Room (SLUG.unionroom.org).
One look for every union's site; the homepage shows the union's own name
(its company name) and never names a particular union or employer.

- Colors: evergreen #1F3D36, marigold #E8A33D, paper #F7F3EA, mist #E6EEE9.
- Fonts: Archivo (headings, menus, buttons), Source Sans 3 (text). Both SIL OFL.
- Logo: a doorway with three people gathered in it. `static/src/img/`:
  `logo.svg`/`logo.png` (light backgrounds), `logo_light.svg` (dark),
  `mark.svg`, `favicon.ico`, `favicon.png`.

Installing the theme on a website sets its logo and favicon; both can be
changed afterwards in Website > Configuration > Settings.

To redraw the logo: `python tools/make_logo.py /path/to/Archivo[wdth,wght].ttf`
(needs fontTools, Pillow and rsvg-convert).

License: LGPL-3.
