#!/usr/bin/env python3
"""Read local events from Mansfield Mt Buller's event search page and write events.json.

Run daily by .github/workflows/events.yml. Standard library only.
Reads the public HTML (robots.txt allows it) and keeps text only: title, dates, town and a link back.
No images, no descriptions. If the page gives zero events or the dates are wrong, the old file is
kept and the run fails (exit 1) so the Action turns red.
"""

import html
import json
import re
import sys
import urllib.request
from datetime import date, datetime, timedelta
from html.parser import HTMLParser
from pathlib import Path
from zoneinfo import ZoneInfo

SOURCE = "https://www.mansfieldmtbuller.com.au/event-search/"
LISTING_PREFIX = "https://www.mansfieldmtbuller.com.au/listing/"
USER_AGENT = "c5l-guide-events/1.0 (+https://guide.cirque5lodge.com)"
OUT_FILE = Path(__file__).resolve().parent.parent / "events.json"

WEEKS_AHEAD = 8
MAX_EVENTS = 30
MAX_PAGES = 3
MIN_PARSED_SHARE = 0.5  # fail the run if fewer listings than this parse cleanly
TITLE_MAX, TOWN_MAX = 120, 40

MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
NEXT_RE = re.compile(r"^[A-Za-z]+,\s+([A-Za-z]+)\s+(\d{1,2}),\s+(\d{4})$")
DATE_RE = r"(\d{1,2})(?:\s+([A-Za-z]{3})[a-z]*)?(?:\s+(\d{4}))?"
RANGE_RE = re.compile(rf"^{DATE_RE}\s+to\s+{DATE_RE}")
SINGLE_RE = re.compile(rf"^{DATE_RE}")


class BadPage(Exception):
    """The page gave nothing usable. The old events.json stays."""


def clean(text: str, limit: int) -> str:
    """Decode entities, collapse whitespace (incl. non-breaking), cap length."""
    text = html.unescape(text).replace("\xa0", " ")
    return re.sub(r"\s+", " ", text).strip()[:limit]


class Listing(HTMLParser):
    """Pull the fields of one listing block."""

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.url = self.title = self.dates = self.town = self.next_date = ""
        self._grab = None  # which field the text belongs to
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        cls = (dict(attrs).get("class") or "").split()
        if tag == "h2" and "fl-post-title" in cls:
            self._in_title = True
        elif tag == "a" and self._in_title and not self.url:
            self.url = html.unescape(dict(attrs).get("href") or "")
            self._grab = "title"
        elif tag == "div" and "listing-event-dates" in cls:
            self._grab = "dates"
        elif tag == "span" and "township" in cls:
            self._grab = "town"
        elif tag == "li" and "rdp-next-occurrence" in cls:
            self._grab = "next_date"

    def handle_endtag(self, tag):
        if tag == "a" and self._grab == "title":
            self._grab = None
        elif tag == "h2":
            self._in_title = False
        elif tag in ("div", "span", "li") and self._grab in ("dates", "town", "next_date"):
            self._grab = None

    def _add(self, data):
        if self._grab == "title":
            self.title += data
        elif self._grab:
            setattr(self, self._grab, getattr(self, self._grab) + data)

    def handle_data(self, data):
        self._add(data)

    def handle_entityref(self, name):
        self._add(f"&{name};")

    def handle_charref(self, name):
        self._add(f"&#{name};")


def parse_next(text: str) -> date:
    """'Friday, December 18, 2026' -> date. Raises ValueError."""
    m = NEXT_RE.match(clean(text, 60))
    if not m or m.group(1)[:3].lower() not in MONTHS:
        raise ValueError(f"next date not understood: {text!r}")
    return date(int(m.group(3)), MONTHS[m.group(1)[:3].lower()], int(m.group(2)))


def parse_end(text: str, start: date) -> date:
    """End date from the card's date text: '18 Dec 2026', '16 to 17 Jan 2027', '20 Dec 2026 (+5 more)'.

    A card with '(+N more)' repeats later; the event shown is the next one only.
    """
    text = clean(text, 80)
    m = RANGE_RE.match(text)
    if not m:
        return start
    day, mon, year = m.group(4), m.group(5), m.group(6)
    if not (day and mon and year):
        raise ValueError(f"range end not understood: {text!r}")
    return date(int(year), MONTHS[mon.lower()], int(day))


def parse_page(page: str) -> tuple[list[dict], int]:
    """Return (events, number of listings seen). Events with bad dates are left out."""
    blocks = page.split('class="fl-post-grid-post')[1:]
    events = []
    for block in blocks:
        item = Listing()
        item.feed(block)
        try:
            start = parse_next(item.next_date)
            end = parse_end(item.dates, start)
            if end < start:
                raise ValueError(f"ends before it starts: {start} to {end}")
        except (ValueError, KeyError) as err:
            print(f"skipped {item.url or '?'}: {err}", file=sys.stderr)
            continue
        title, town, url = clean(item.title, TITLE_MAX), clean(item.town, TOWN_MAX), item.url.strip()
        if not title or not url.startswith(LISTING_PREFIX):
            print(f"skipped listing with no title or an unexpected link: {url!r}", file=sys.stderr)
            continue
        events.append({"title": title, "start": start.isoformat(), "end": end.isoformat(),
                       "town": town, "url": url})
    return events, len(blocks)


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read(3_000_000).decode("utf-8", errors="replace")


def collect(fetch_page=fetch, today: date | None = None) -> list[dict]:
    """Read page 1, then further pages only while they add events inside the window."""
    today = today or datetime.now(ZoneInfo("Australia/Melbourne")).date()
    horizon = today + timedelta(weeks=WEEKS_AHEAD)
    found: dict[str, dict] = {}
    seen = parsed = 0
    for number in range(1, MAX_PAGES + 1):
        url = SOURCE if number == 1 else f"{SOURCE}?fwp_paged={number}"
        events, count = parse_page(fetch_page(url))
        seen, parsed = seen + count, parsed + len(events)
        new = [e for e in events if e["url"] not in found]
        found.update({e["url"]: e for e in new})
        last_start = max((e["start"] for e in events), default="")
        if not new or last_start >= horizon.isoformat():
            break  # nothing new, or the list already runs past the window
    if seen == 0:
        raise BadPage("no listings found on the page: its layout may have changed")
    if parsed < seen * MIN_PARSED_SHARE:
        raise BadPage(f"only {parsed} of {seen} listings had readable dates")
    window = [e for e in found.values()
              if e["end"] >= today.isoformat() and e["start"] <= horizon.isoformat()]
    if not window:
        raise BadPage(f"no events between {today} and {horizon}")
    window.sort(key=lambda e: (e["start"], e["end"], e["title"]))
    return window[:MAX_EVENTS]


def main() -> int:
    try:
        events = collect()
    except (BadPage, OSError) as err:
        print(f"events.json NOT updated: {err}", file=sys.stderr)
        return 1
    today = datetime.now(ZoneInfo("Australia/Melbourne")).date().isoformat()
    body = {"updated": today, "source": SOURCE, "events": events}
    OUT_FILE.write_text(json.dumps(body, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {len(events)} events to {OUT_FILE.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
