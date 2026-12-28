# Cirque 5 Lodge guest guide

A small public guide (a home page and four inner pages) for guests, reached from a QR code on the lodge TV and the fridge card.
Plain static files: no server, no database, no tracking, no cookies. The page asks no other site for anything; the "What's on" list is read once a day by a GitHub Action (see below).
It is not connected to the lodge PC, the panel or bookings. Nothing here is private: no Wi-Fi password.

Looks like the lodge TV welcome (`c5l-panel/web/tv-screen.css`): night-blue ground, Gelasio and
Selawik fonts (SIL OFL, licences in `fonts/`), the lodge crest and the logo's orange and teal.
The arch is the lodge's stained-glass front door: it frames the menu photos and the leadlight pictures on the Games page.

## What is in it

| File | What |
|---|---|
| `index.html` | Home: menu, live view link, the owners' welcome, gallery, check-in and check-out, events, area |
| `house.html` | Contacts, house notes, how things work, bins, checking out |
| `things-to-do.html` | Swimming, walks, family days, bikes, Swaga shuttles, horses, wine, winter, drive times, calendar |
| `food.html` | Places to eat, and groceries |
| `games.html` | Board games and badminton |
| `credits.html` | Who took each photo from outside, with its licence. Linked from every footer |
| `site-header/` | The header from cirque5lodge.com (Lodgify): same links, logo and font (Roboto, SIL OFL). No script. The same folder is in the shop repo (`cirque5-lodge-shop`, `public/site-header/`): change both |
| `guide.css` | All styles. Mobile first, one breakpoint at 701px |
| `guide.js`, `sw.js` | Registers the offline copy (after one visit the page opens with no signal) and draws the "What's on" list from `events.json` |
| `events.json` | Next 8 weeks of local events. Written by the Action, never by hand |
| `tools/read_events.py` | The reader: Python standard library only. Tests in `tools/tests/` |
| `.github/workflows/events.yml` | Runs the reader daily at 20:17 UTC (about 7am Melbourne) and commits `events.json` if it changed |
| `fonts/` | Gelasio and Selawik, copied from the lodge TV |
| `img/` | Resized WebP copies of the lodge photos, all EXIF and GPS removed |
| `img/web/` | Photos of the area from Wikimedia Commons and Flickr (CC0, CC BY, CC BY-SA). Adding one: check the licence at its source and add it to `credits.html` |
| `img/swaga/` | Photos from swaga.travel, used with their permission (23 Dec 2026). Only for Swaga's part of the guide |
| `player/8.10.0/` | Video.js 8.10.0 (Apache 2.0, `LICENSE` beside it), byte for byte from npm. The live view on cirque5lodge.com loads it from here with an integrity check, so never change a file in this folder: a new version gets a new folder. Not in the offline copy |
| `favicon-96.png`, `apple-touch-icon.png` | Tab and phone home screen icons, made from the logo cirque5lodge.com uses for its tab icon |
| `_headers` | Security and cache headers for Cloudflare Pages and Netlify |
| `tools/build-images.sh` | Rebuilds `img/` from the lodge photos (folders given in `PHOTOS_WEB` and `PHOTOS_AIR`) |
| `tools/make-glass.py` | Draws the leadlight pictures (inline SVG in `games.html` and the home menu) |
| `tools/make-tiles.py` | Draws the small square pictures for places with no free photo |
| `tools/make-card.py`, `print/` | The fridge card |

About 2.5 MB is saved on the first visit, so every page opens offline. The photos in `img/web/` (3.3 MB) are not: each is saved once it has been seen.
Places with no free photo have a drawing. Never use a stock photo of somewhere else for them.

## What's on (events.json)

Once a day the Action reads the public page https://www.mansfieldmtbuller.com.au/event-search/
(robots.txt allows it; Olivier approved it) and writes `events.json`: title, start and end date, town and a link back.
Text only, no images or descriptions. Nothing else reads that site: not the lodge PC, not ou-server.

- The site pages with JavaScript, so `?fwp_paged=2` returns page 1 again. The reader asks for page 2 only if page 1 ends
  inside the 8 weeks, and stops when a page adds nothing new. Page 1 alone covers about 9 weeks today.
- A repeating event (shown on the source as "+18 more") appears once, on its next date.
- **If the page gives no events, or most dates cannot be read, the old `events.json` stays and the run fails (red).**
  GitHub emails the repo owner on a failed scheduled run. Fix `tools/read_events.py` and run it again
  (Actions, Update events, Run workflow).
- The page hides "What's on" if the file is empty, its `updated` date is over 21 days old, or an event has ended.
- Test: `python3 -I tools/tests/test_read_events.py`. Run the reader by hand: `python3 -I tools/read_events.py`.
- GitHub turns off a scheduled workflow after 60 days without repo activity; the daily commit keeps it alive.
  If events stop updating, check the Actions tab first.

## Preview

    python3 -m http.server 8000      # from this folder, then open http://localhost:8000

Opening `index.html` as a file works too, without the offline copy.

## Where it lives

GitHub Pages, from `main` of `Cirque5lodge/c5l-guide`, at https://guide.cirque5lodge.com (HTTPS enforced).
Push to `main` and it is live in about a minute. DNS: one record in Cloudflare, `guide` CNAME `cirque5lodge.github.io`
(DNS only, grey cloud, so GitHub can issue the certificate). `CNAME` and `.nojekyll` in this folder are for Pages.

GitHub Pages ignores `_headers`, so the security headers there are not sent; the page needs none to work.
`_headers` is kept for a host that reads it.

After any change to a file the page loads, open the page on a phone, switch to flight mode, reload; it should still open.

## Fridge card

`print/fridge-card.pdf` (A6) and `.svg`: crest, "Scan for the lodge guide", the QR code and the plain address.
Rebuild with `python3 tools/make-card.py <path to C5L>/c5l-services/tv-welcome/wifi_qr.py` (needs `rsvg-convert`).
The same address is on the lodge TV, in the Wi-Fi card. Never print the Wi-Fi password on this card.

## Changing it

- **Site header:** the links are in all six pages, and in the shop's page. When a link changes on cirque5lodge.com, change them all. Book Now opens in AUD.
- **Text:** edit the page. The header, tabs and footer are repeated in each inner page, so change all four.
- **New page:** add it to the menu in `index.html`, the tabs in each inner page, and `CORE` in `sw.js`.
- **Check-in and check-out times:** the `times` list in the `stay` section.
- **Photos from the lodge's website** (`glass`, `summit`, `fireside`, `gate`, `lift`, `pheasant`) were resized from the copies in the
  cirque-shop design project, not by `build-images.sh`.
- **Photos:** add the file to `tools/build-images.sh`, run it, then add the `<li>` to the gallery with real alt text.
- **Events:** never edit `events.json` by hand; the next run overwrites it.
- **After any change** to a file the page loads, bump `CACHE` in `sw.js` (add one to the number) so guests who
  visited before get the new version.

## Where the text comes from

The owners' guest folder at the lodge, photographed 22 Dec 2026. Never copied here, because the page is public: the
Wi-Fi password and where the key lockbox is. Changed from the folder, because it was wrong or contradicted itself:

- Fire information line: now VicEmergency 1800 226 226 (the folder had the old bushfire line, 1800 240 667).
- Power outages: now AusNet 13 17 99 (the folder had 13 16 88, which is no Victorian power company's number).
- Mt Buller via ferrata: ages 13 and over, with height, weight and experience rules (the folder said all ages and fitness levels).
- Telephone Box Junction cafe opens in winter only, so the summer ideas no longer send people there for coffee.
- Mansfield is about 20 minutes away (the folder said both 15 and 23; Olivier, 22 Dec 2026).
- No fire in the hearth in the summer ideas: the house rules say never in summer.
- Mt Buller's height (1,861 m in the folder) is left out; the summit is about 1,805 m.
- The "Local's Day Out" shuttle is now Swaga (same vans, newer times). Fares, times and dates are from swaga.travel, 23 Dec 2026.
  They run to 29 March 2027: take them down or renew them after that.
- The Alpine Epic was closed for rebuilding on 23 Dec 2026 (resort trail report). Remove that line when it reopens.

Prices, hours and shuttle times go out of date. Check them each season.

## Needs the owners

- The real story of the lodge, if they want one. The welcome from their folder stands there now.
- Check the photo captions and alt text say what the owners would say.
- The "chairlift at sunset", "sunset on the ridges" and "snow gums" photos are from the lodge's website set;
  confirm where they were taken before captions name a place.
