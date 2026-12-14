"""Tests for tools/read_events.py. Run: python3 -I tools/tests/test_read_events.py"""
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import read_events as r  # noqa: E402

FIXTURE = (Path(__file__).parent / "fixture.html").read_text(encoding="utf-8")
TODAY = date(2026, 12, 14)


class ParsePage(unittest.TestCase):
    def setUp(self):
        self.events, self.seen = r.parse_page(FIXTURE)
        self.by_url = {e["url"].rsplit("/", 2)[-2]: e for e in self.events}

    def test_counts_listings_and_drops_bad_ones(self):
        self.assertEqual(self.seen, 7)
        self.assertEqual(sorted(self.by_url), ["carols", "cross", "enduro", "far", "market"])

    def test_single_day(self):
        e = self.by_url["carols"]
        self.assertEqual((e["start"], e["end"], e["town"]), ("2026-12-18", "2026-12-18", "Mansfield"))
        self.assertEqual(e["title"], "Community Christmas Picnic and Carols")

    def test_entities_and_nbsp_decoded(self):
        self.assertEqual(self.by_url["market"]["title"], "Mansfield Farmers’ Market")

    def test_markup_in_title_stays_text(self):
        self.assertEqual(self.by_url["enduro"]["title"], "Enduro <b>Tour</b>")

    def test_recurring_card_shows_next_day_only(self):
        e = self.by_url["market"]
        self.assertEqual((e["start"], e["end"]), ("2026-12-28", "2026-12-28"))

    def test_range_same_month(self):
        e = self.by_url["enduro"]
        self.assertEqual((e["start"], e["end"], e["town"]), ("2027-01-16", "2027-01-17", "Mount Buller"))

    def test_range_across_years(self):
        e = self.by_url["cross"]
        self.assertEqual((e["start"], e["end"]), ("2026-12-30", "2027-01-02"))

    def test_only_links_back_to_the_source_site(self):
        self.assertTrue(all(e["url"].startswith(r.LISTING_PREFIX) for e in self.events))

    def test_end_before_start_is_dropped(self):
        page = FIXTURE.replace("16 to 17&nbsp;Jan&nbsp;2027", "16 to 2&nbsp;Jan&nbsp;2020")
        events, _ = r.parse_page(page)
        self.assertNotIn("enduro", [e["url"].rsplit("/", 2)[-2] for e in events])


class Collect(unittest.TestCase):
    def setUp(self):
        self.requested = []

    def pages(self, *htmls):
        """Serve the pages in order, then the last one again (as the live site does)."""
        return lambda url: htmls[min(self.requested.append(url) or len(self.requested) - 1, len(htmls) - 1)]

    def test_window_filters_and_sorts(self):
        events = r.collect(self.pages(FIXTURE), today=TODAY)
        self.assertEqual([e["url"].rsplit("/", 2)[-2] for e in events],
                         ["carols", "market", "cross", "enduro"])  # "far" is past 8 weeks

    def test_stops_when_page_two_repeats_page_one(self):
        # The live site ignores ?fwp_paged and returns page 1 again: no loop, no duplicates.
        events = r.collect(self.pages(FIXTURE, FIXTURE), today=TODAY)
        self.assertEqual(len(events), 4)

    def test_zero_listings_fails(self):
        with self.assertRaises(r.BadPage):
            r.collect(self.pages("<html>layout changed</html>"), today=TODAY)

    def test_no_events_in_window_fails(self):
        with self.assertRaises(r.BadPage):
            r.collect(self.pages(FIXTURE), today=date(2028, 1, 1))

    def test_mostly_unreadable_dates_fail(self):
        broken = FIXTURE.replace("Friday, December 18, 2026", "x").replace("Monday, December 28, 2026", "x") \
            .replace("Saturday, January 16, 2027", "x").replace("Wednesday, December 30, 2026", "x")
        with self.assertRaises(r.BadPage):
            r.collect(self.pages(broken), today=TODAY)


class KeepOldFile(unittest.TestCase):
    def test_failed_run_leaves_the_file_alone(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "events.json"
            out.write_text("OLD")
            old_out, old_collect = r.OUT_FILE, r.collect
            r.OUT_FILE = out
            r.collect = lambda: (_ for _ in ()).throw(r.BadPage("test"))
            try:
                self.assertEqual(r.main(), 1)
            finally:
                r.OUT_FILE, r.collect = old_out, old_collect
            self.assertEqual(out.read_text(), "OLD")


if __name__ == "__main__":
    unittest.main()
