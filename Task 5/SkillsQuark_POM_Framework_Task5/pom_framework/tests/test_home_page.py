# =============================================================
# tests/test_home_page.py  —  HomePage Test Suite
# Skills Quark Internship | POM Framework Task 5
#
# Tests consume the HomePage Page Object exclusively.
# No direct Selenium calls, no By/find_element in test code.
# =============================================================
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.config import BOOKS_PER_PAGE


@pytest.mark.usefixtures("driver")
class TestHomePage:
    """
    Test Suite: HomePage
    Covers: title, book grid, prices, ratings, pagination, sidebar.
    """

    # ─────────────────────────────────────────────────────────
    # TC-HP-001  Page title
    # ─────────────────────────────────────────────────────────
    def test_page_title_contains_books_to_scrape(self, home_page):
        """
        TC-HP-001 | Critical
        Homepage title must contain 'Books to Scrape'.
        Verifies that the correct site loaded.
        """
        home_page.open_home()
        title = home_page.get_page_title()
        assert "Books to Scrape" in title, (
            f"Expected 'Books to Scrape' in title, got: '{title}'"
        )

    # ─────────────────────────────────────────────────────────
    # TC-HP-002  Book grid renders
    # ─────────────────────────────────────────────────────────
    def test_homepage_renders_20_books(self, home_page):
        """
        TC-HP-002 | Critical
        Homepage must render exactly 20 book cards (default pagination).
        """
        home_page.open_home()
        count = home_page.get_book_count()
        assert count == BOOKS_PER_PAGE, (
            f"Expected {BOOKS_PER_PAGE} books, got {count}"
        )

    # ─────────────────────────────────────────────────────────
    # TC-HP-003  All prices have £ symbol
    # ─────────────────────────────────────────────────────────
    def test_all_prices_have_currency_symbol(self, home_page):
        """
        TC-HP-003 | High
        Every book card must display a price starting with '£'.
        """
        home_page.open_home()
        prices = home_page.get_all_prices()
        assert len(prices) == BOOKS_PER_PAGE, (
            f"Expected {BOOKS_PER_PAGE} price elements, found {len(prices)}"
        )
        for price in prices:
            assert price.startswith("£"), (
                f"Price '{price}' missing £ symbol"
            )

    # ─────────────────────────────────────────────────────────
    # TC-HP-004  All ratings are valid
    # ─────────────────────────────────────────────────────────
    def test_all_ratings_are_valid(self, home_page):
        """
        TC-HP-004 | High
        Every book card must have a star-rating CSS class
        from the set {One, Two, Three, Four, Five}.
        """
        home_page.open_home()
        ratings = home_page.get_all_ratings()
        valid   = {"One", "Two", "Three", "Four", "Five"}
        for rating in ratings:
            assert rating in valid, (
                f"Invalid rating class '{rating}'"
            )

    # ─────────────────────────────────────────────────────────
    # TC-HP-005  Next page button exists
    # ─────────────────────────────────────────────────────────
    def test_next_button_is_present(self, home_page):
        """
        TC-HP-005 | Medium
        Homepage (page 1 of 50) must show a 'next' pagination button.
        """
        home_page.open_home()
        assert home_page.has_next_button(), (
            "Next button should be present on page 1"
        )

    # ─────────────────────────────────────────────────────────
    # TC-HP-006  Pagination to page 2
    # ─────────────────────────────────────────────────────────
    def test_next_page_navigation(self, home_page):
        """
        TC-HP-006 | High
        Clicking 'next' must navigate to page-2 URL and
        render another full set of book cards.
        """
        home_page.open_home()
        home_page.click_next_page()
        assert "page-2" in home_page.get_current_url(), (
            f"Expected 'page-2' in URL after clicking Next, "
            f"got: {home_page.get_current_url()}"
        )
        count = home_page.get_book_count()
        assert count > 0, "Page 2 should render books"

    # ─────────────────────────────────────────────────────────
    # TC-HP-007  Sidebar has many categories
    # ─────────────────────────────────────────────────────────
    def test_sidebar_has_more_than_ten_categories(self, home_page):
        """
        TC-HP-007 | Medium
        Left sidebar must list more than 10 category links,
        including the 'Books' top-level link.
        """
        home_page.open_home()
        cats = home_page.get_sidebar_categories()
        assert len(cats) > 10, (
            f"Expected > 10 categories, found {len(cats)}"
        )

    # ─────────────────────────────────────────────────────────
    # TC-HP-008  No previous button on page 1
    # ─────────────────────────────────────────────────────────
    def test_no_prev_button_on_homepage(self, home_page):
        """
        TC-HP-008 | Medium  (Documents known bug BUG-005)
        The homepage (page 1) should NOT show a 'previous' button.
        NOTE: This test documents expected behaviour; if the bug is
        present, the assertion will fail and expose it.
        """
        home_page.open_home()
        # Expected: False (no prev button on first page)
        prev_present = home_page.has_prev_button()
        assert not prev_present, (
            "BUG-005: 'Previous' button should be absent on page 1"
        )
