# =============================================================
# tests/test_book_detail_page.py  —  BookDetailPage Test Suite
# Skills Quark Internship | POM Framework Task 5
# =============================================================
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.config import BASE_URL, MYSTERY_URL


@pytest.mark.usefixtures("driver")
class TestBookDetailPage:
    """
    Test Suite: BookDetailPage
    Covers: title, price, availability, rating, description, UPC, breadcrumb.
    """

    # Shared: navigate to homepage and click first book (done once per class)
    @pytest.fixture(autouse=True)
    def navigate_to_first_book(self, detail_page):
        """Open homepage, click first book, land on detail page."""
        detail_page.open(BASE_URL)
        detail_page._click(
            (__import__('selenium.webdriver.common.by',
             fromlist=['By']).By.CSS_SELECTOR,
             "article.product_pod h3 a")
        )

    # ─────────────────────────────────────────────────────────
    # TC-DP-001  Detail page has title
    # ─────────────────────────────────────────────────────────
    def test_detail_page_has_title(self, detail_page):
        """
        TC-DP-001 | Critical
        Book detail page must render a non-empty H1 title.
        """
        title = detail_page.get_title()
        assert len(title) > 0, "Book detail H1 title should not be empty"

    # ─────────────────────────────────────────────────────────
    # TC-DP-002  Price has £ symbol
    # ─────────────────────────────────────────────────────────
    def test_detail_price_has_currency(self, detail_page):
        """
        TC-DP-002 | Critical
        Book price on detail page must begin with '£'.
        """
        assert detail_page.price_starts_with_currency("£"), (
            f"Price '{detail_page.get_price()}' missing £ symbol"
        )

    # ─────────────────────────────────────────────────────────
    # TC-DP-003  Availability shown
    # ─────────────────────────────────────────────────────────
    def test_availability_text_present(self, detail_page):
        """
        TC-DP-003 | High
        Availability element must contain 'In stock' or 'Out of stock'.
        """
        avail = detail_page.get_availability().lower()
        assert "in stock" in avail or "out of stock" in avail, (
            f"Unexpected availability text: '{avail}'"
        )

    # ─────────────────────────────────────────────────────────
    # TC-DP-004  Star rating valid
    # ─────────────────────────────────────────────────────────
    def test_star_rating_is_valid(self, detail_page):
        """
        TC-DP-004 | High
        Star rating on detail page must be One, Two, Three, Four or Five.
        """
        rating = detail_page.get_rating()
        valid  = {"One", "Two", "Three", "Four", "Five"}
        assert rating in valid, (
            f"Invalid rating '{rating}' on detail page"
        )

    # ─────────────────────────────────────────────────────────
    # TC-DP-005  Product table has UPC
    # ─────────────────────────────────────────────────────────
    def test_product_table_has_upc(self, detail_page):
        """
        TC-DP-005 | Medium
        Product info table must contain a non-empty UPC code.
        """
        upc = detail_page.get_upc()
        assert len(upc) > 0, "UPC should be present in product table"

    # ─────────────────────────────────────────────────────────
    # TC-DP-006  Breadcrumb depth
    # ─────────────────────────────────────────────────────────
    def test_breadcrumb_has_at_least_3_levels(self, detail_page):
        """
        TC-DP-006 | Low
        Detail page breadcrumb must have at least 3 levels:
        Home > Category > Book Title.
        """
        crumbs = detail_page.get_breadcrumbs()
        assert len(crumbs) >= 3, (
            f"Expected ≥3 breadcrumb levels, got {len(crumbs)}: {crumbs}"
        )
