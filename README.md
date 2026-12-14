# Cirque 5 Lodge guest guide

A one-page public guide for guests, reached from a QR code on the lodge TV and the fridge card.
Plain static files: no server, no database, no tracking, no cookies, no calls to other sites.
It is not connected to the lodge PC, the panel or bookings. Nothing here is private: no Wi-Fi password.

Looks like the lodge TV welcome (`c5l-panel/web/tv-screen.css`): night-blue ground, Gelasio and
Selawik fonts (SIL OFL, licences in `fonts/`), the lodge crest and the logo's orange and teal.

## What is in it

| File | What |
|---|---|
| `index.html` | The page: welcome, live view link, story (placeholder), gallery, check-in and check-out, area |
| `guide.css` | All styles. Mobile first, one breakpoint at 701px |
| `guide.js`, `sw.js` | Registers the offline copy. After one visit the page opens with no signal |
| `fonts/` | Gelasio and Selawik, copied from the lodge TV |
| `img/` | Resized WebP copies of the lodge photos, all EXIF and GPS removed |
| `icon.svg` | Tab icon |
| `_headers` | Security and cache headers for Cloudflare Pages and Netlify |
| `tools/build-images.sh` | Rebuilds `img/` from the lodge photos (folders given in `PHOTOS_WEB` and `PHOTOS_AIR`) |
| `tools/make-card.py`, `print/` | The fridge card |

First load on a phone is about 110 KB (photo, two fonts, CSS). The gallery adds about 1.5 MB, loaded as guests
scroll and cached for offline. The whole folder is under 2 MB.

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

- **Text:** edit `index.html`. The story is a placeholder in the `story` section: replace the paragraph.
- **Check-in and check-out times:** the `times` list in the `stay` section.
- **Photos:** add the file to `tools/build-images.sh`, run it, then add the `<li>` to the gallery with real alt text.
- **After any change** to a file the page loads, bump `CACHE` in `sw.js` (for example `c5l-guide-2`) so guests who
  visited before get the new version.

## Needs the owners

- The real story (the placeholder says it is coming; nothing about history has been invented).
- Check the photo captions and alt text say what the owners would say.
- Whether to keep the Wi-Fi line ("on the lodge TV") or drop it.
- The "chairlift at sunset", "sunset on the ridges" and "snow gums" photos are from the lodge's website set;
  confirm where they were taken before captions name a place.
