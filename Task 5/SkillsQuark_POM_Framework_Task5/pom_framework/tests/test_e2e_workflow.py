# =============================================================
# tests/test_e2e_workflow.py  —  End-to-End Workflow Tests
# Skills Quark Internship | POM Framework Task 5
#
# These tests exercise multi-page user journeys that span
# HomePage → CategoryPage → BookDetailPage, demonstrating
# how Page Objects compose to describe real workflows.
# =============================================================
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.home_page        import HomePage
from pages.category_page    import CategoryPage
from pages.book_detail_page import BookDetailPage
from config.config          import BASE_URL, MYSTERY_URL
from selenium.webdriver.common.by import By


@pytest.mark.usefixtures("driver")
class TestE2EWorkflow:
    """
    End-to-End Test Suite
    Tests complete user journeys across multiple pages.
    Each test instantiates Page Objects on the fly to show
    page-to-page transitions clearly.
    """

    # ─────────────────────────────────────────────────────────
    # TC-E2E-001  Browse to category via sidebar
    # ─────────────────────────────────────────────────────────
    def test_navigate_to_mystery_via_sidebar(self, driver):
        """
        TC-E2E-001 | Critical
        User Journey: Home → click 'Mystery' in sidebar → verify category.

        Demonstrates: HomePage and CategoryPage composed in one test.
        """
        home = HomePage(driver)
        home.open_home()

        # Sidebar click navigates to category page
        home.click_category("Mystery")

        # Now we're on a CategoryPage — assert heading and URL
        cat = CategoryPage(driver)
        assert cat.get_heading() == "Mystery", (
            "Sidebar navigation to Mystery failed"
        )
        assert cat.is_url_containing("mystery"), (
            f"URL should contain 'mystery': {cat.get_current_url()}"
        )

    # ─────────────────────────────────────────────────────────
    # TC-E2E-002  Browse category → open book detail
    # ─────────────────────────────────────────────────────────
    def test_category_to_book_detail(self, driver):
        """
        TC-E2E-002 | Critical
        User Journey: Mystery category → click first book → detail page.

        Verifies the full drill-down path a real user takes.
        """
        # Step 1: land on Mystery category
        cat = CategoryPage(driver)
        cat.open_category(MYSTERY_URL)
        first_title = cat.get_book_titles()[0]

        # Step 2: click first book card link
        first_link = driver.find_elements(By.CSS_SELECTOR,
                                          "article.product_pod h3 a")[0]
        first_link.click()

        # Step 3: verify detail page
        detail = BookDetailPage(driver)
        page_title = detail.get_title()
        assert len(page_title) > 0, "Detail page title should not be empty"
        assert detail.price_starts_with_currency("£"), (
            "Detail page price missing £ symbol"
        )
        avail = detail.get_availability().lower()
        assert "stock" in avail, (
            f"Unexpected availability: '{avail}'"
        )

    # ─────────────────────────────────────────────────────────
    # TC-E2E-003  Pagination: page 1 → page 2 → books present
    # ─────────────────────────────────────────────────────────
    def test_paginate_through_catalogue(self, driver):
        """
        TC-E2E-003 | High
        User Journey: Home page 1 → Next → page 2 → verify books.
        """
        home = HomePage(driver)
        home.open_home()

        p1_count = home.get_book_count()
        assert p1_count == 20, f"Page 1 should have 20 books, got {p1_count}"

        home.click_next_page()

        assert "page-2" in home.get_current_url(), (
            "URL should contain page-2 after clicking Next"
        )
        p2_count = home.get_book_count()
        assert p2_count > 0, "Page 2 should render books"

    # ─────────────────────────────────────────────────────────
    # TC-E2E-004  Sidebar category filtering is consistent
    # ─────────────────────────────────────────────────────────
    def test_sidebar_category_filter_is_consistent(self, driver):
        """
        TC-E2E-004 | High
        Navigate to Science via sidebar; verify heading, breadcrumb,
        URL, and prices are internally consistent.
        """
        home = HomePage(driver)
        home.open_home()
        home.click_category("Science")

        cat = CategoryPage(driver)
        heading  = cat.get_heading()
        crumb    = cat.get_active_breadcrumb()
        url_ok   = cat.is_url_containing("science")
        has_books = cat.get_book_count() > 0
        prices_ok = cat.all_prices_have_currency("£")

        assert heading   == "Science", f"Heading mismatch: '{heading}'"
        assert crumb     == "Science", f"Breadcrumb mismatch: '{crumb}'"
        assert url_ok,                  "URL should contain 'science'"
        assert has_books,               "Science category should have books"
        assert prices_ok,               "All prices should have £ symbol"

    # ─────────────────────────────────────────────────────────
    # TC-E2E-005  Book detail back-navigation
    # ─────────────────────────────────────────────────────────
    def test_back_navigation_from_detail(self, driver):
        """
        TC-E2E-005 | Medium
        After opening a book detail page, browser Back returns to
        the category listing with books still rendered.
        """
        # Go to Mystery, click first book
        cat = CategoryPage(driver)
        cat.open_category(MYSTERY_URL)
        first_link = driver.find_elements(By.CSS_SELECTOR,
                                          "article.product_pod h3 a")[0]
        first_link.click()

        # Verify we're on detail page
        detail = BookDetailPage(driver)
        assert len(detail.get_title()) > 0, "Should be on detail page"

        # Go back
        detail.go_back()

        # Verify we're back on category page
        cat2 = CategoryPage(driver)
        assert cat2.get_book_count() > 0, (
            "After back-navigation, category page should show books"
        )
        assert cat2.is_url_containing("mystery"), (
            "After back, URL should still contain 'mystery'"
        )
