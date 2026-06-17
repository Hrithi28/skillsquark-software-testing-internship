# =============================================================
# tests/test_category_page.py  —  CategoryPage Test Suite
# Skills Quark Internship | POM Framework Task 5
# =============================================================
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.config import MYSTERY_URL, TRAVEL_URL, SCIENCE_URL


@pytest.mark.usefixtures("driver")
class TestCategoryPage:
    """
    Test Suite: CategoryPage
    Covers: heading, breadcrumb, URL, prices, ratings, pagination.
    """

    # ─────────────────────────────────────────────────────────
    # TC-CP-001  Mystery heading
    # ─────────────────────────────────────────────────────────
    def test_mystery_page_heading(self, category_page):
        """
        TC-CP-001 | High
        Category heading H1 must read 'Mystery' after filter applied.
        """
        category_page.open_category(MYSTERY_URL)
        heading = category_page.get_heading()
        assert heading == "Mystery", (
            f"Expected heading 'Mystery', got '{heading}'"
        )

    # ─────────────────────────────────────────────────────────
    # TC-CP-002  Mystery URL slug
    # ─────────────────────────────────────────────────────────
    def test_mystery_url_contains_mystery(self, category_page):
        """
        TC-CP-002 | High
        URL must contain 'mystery' after navigating to Mystery category.
        """
        category_page.open_category(MYSTERY_URL)
        assert category_page.is_url_containing("mystery"), (
            f"'mystery' not in URL: {category_page.get_current_url()}"
        )

    # ─────────────────────────────────────────────────────────
    # TC-CP-003  Mystery breadcrumb
    # ─────────────────────────────────────────────────────────
    def test_mystery_breadcrumb_is_correct(self, category_page):
        """
        TC-CP-003 | Medium
        Last breadcrumb item must read 'Mystery'.
        """
        category_page.open_category(MYSTERY_URL)
        crumb = category_page.get_active_breadcrumb()
        assert crumb == "Mystery", (
            f"Expected breadcrumb 'Mystery', got '{crumb}'"
        )

    # ─────────────────────────────────────────────────────────
    # TC-CP-004  Mystery books present
    # ─────────────────────────────────────────────────────────
    def test_mystery_category_has_books(self, category_page):
        """
        TC-CP-004 | High
        Mystery category must return at least 1 book.
        """
        category_page.open_category(MYSTERY_URL)
        count = category_page.get_book_count()
        assert count > 0, "Mystery category should contain at least 1 book"

    # ─────────────────────────────────────────────────────────
    # TC-CP-005  Mystery prices have £
    # ─────────────────────────────────────────────────────────
    def test_mystery_all_prices_have_currency(self, category_page):
        """
        TC-CP-005 | High
        All prices on Mystery page must start with £.
        """
        category_page.open_category(MYSTERY_URL)
        assert category_page.all_prices_have_currency("£"), (
            "One or more prices in Mystery category missing £ symbol"
        )

    # ─────────────────────────────────────────────────────────
    # TC-CP-006  Mystery ratings valid
    # ─────────────────────────────────────────────────────────
    def test_mystery_ratings_are_valid(self, category_page):
        """
        TC-CP-006 | Medium
        Each book in Mystery must have a One–Five star-rating class.
        """
        category_page.open_category(MYSTERY_URL)
        assert category_page.all_ratings_valid(), (
            "One or more Mystery books have an invalid star-rating class"
        )

    # ─────────────────────────────────────────────────────────
    # TC-CP-007  Science heading
    # ─────────────────────────────────────────────────────────
    def test_science_page_heading(self, category_page):
        """
        TC-CP-007 | High
        Category heading must read 'Science' after navigation.
        """
        category_page.open_category(SCIENCE_URL)
        heading = category_page.get_heading()
        assert heading == "Science", (
            f"Expected 'Science', got '{heading}'"
        )

    # ─────────────────────────────────────────────────────────
    # TC-CP-008  Travel heading
    # ─────────────────────────────────────────────────────────
    def test_travel_page_heading(self, category_page):
        """
        TC-CP-008 | Medium
        Category heading must read 'Travel' after navigation.
        """
        category_page.open_category(TRAVEL_URL)
        heading = category_page.get_heading()
        assert heading == "Travel", (
            f"Expected 'Travel', got '{heading}'"
        )

    # ─────────────────────────────────────────────────────────
    # TC-CP-009  Travel breadcrumb
    # ─────────────────────────────────────────────────────────
    def test_travel_breadcrumb(self, category_page):
        """
        TC-CP-009 | Low
        Active breadcrumb on Travel page must read 'Travel'.
        """
        category_page.open_category(TRAVEL_URL)
        crumb = category_page.get_active_breadcrumb()
        assert crumb == "Travel", (
            f"Expected breadcrumb 'Travel', got '{crumb}'"
        )

    # ─────────────────────────────────────────────────────────
    # TC-CP-010  Book titles non-empty
    # ─────────────────────────────────────────────────────────
    def test_book_titles_are_not_empty(self, category_page):
        """
        TC-CP-010 | Medium
        Every book card title in Mystery must be non-empty string.
        """
        category_page.open_category(MYSTERY_URL)
        titles = category_page.get_book_titles()
        assert len(titles) > 0, "Expected at least one book title"
        for t in titles:
            assert t and len(t.strip()) > 0, (
                "A book card has an empty title attribute"
            )
