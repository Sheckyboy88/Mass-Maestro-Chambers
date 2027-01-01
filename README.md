# Mass Maestro Chambers

The voting booth's own page: <https://sheckyboy88.github.io/Mass-Maestro-Chambers/>

This repo holds only the page and its icons. Songs, grades and logins stay in the Google Sheet, reached through the
Apps Script web app (its `/exec` link is in `config.js`), so the page needs no server of its own.

- `index.html`: built from the Apps Script `Index.html` by `python3 tools/build_site.py path/to/Index.html`
  (adds the phone layout, title, icons and home-screen manifest). Rebuild it whenever Index.html changes.
- `config.js`: `BOOTH_API`, the Apps Script `/exec` link. It stays the same when a new version is deployed.
- `manifest.webmanifest`, `icons/`: the home-screen name ("Maestro") and logo.

Code.gs must be v2.5 or later (it has `doPost`, which this page calls), and the first two numbers of the versions
have to match: this page is v2.8, so Code.gs must be v2.8 too (it says which year each song belongs to, and that the drip-feed is over). A third number
(2.5.1, 2.5.2) is a change to this page alone, so Code.gs stays as it is and needs no new deployment.
