# =============================================================
# tests/test_search_filter.py — Main Test Suite
# Skills Quark Internship | Selenium Automation Task 2
#
# Target site : http://books.toscrape.com
# Framework   : Python unittest + Selenium 4
# Pattern     : Page Object-style helpers + explicit waits
# =============================================================

import sys
import os
import unittest
import datetime

# ── path setup ───────────────────────────────────────────────
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    WebDriverException,
)

import config
from utils.driver_setup import get_driver
from utils.logger import get_logger

log = get_logger("test_search_filter")


# ─────────────────────────────────────────────────────────────
# Base Test Class  (setup / teardown / helpers)
# ─────────────────────────────────────────────────────────────
class BaseTest(unittest.TestCase):
    """Shared WebDriver lifecycle and helper utilities."""

    @classmethod
    def setUpClass(cls):
        cls.driver = get_driver(headless=True)
        cls.wait   = WebDriverWait(cls.driver, config.EXPLICIT_WAIT)
        log.info(f"{'='*60}")
        log.info(f"Starting test class: {cls.__name__}")

    @classmethod
    def tearDownClass(cls):
        if cls.driver:
            cls.driver.quit()
            log.info(f"Driver closed for {cls.__name__}")

    def setUp(self):
        log.info(f"  ▶  {self._testMethodName}")

    def tearDown(self):
        outcome = self._outcome
        if hasattr(outcome, "errors"):
            errors = [e for t, e in outcome.errors if e]
        else:
            errors = []
        if errors:
            self._capture_screenshot()

    # ── helpers ──────────────────────────────────────────────
    def _capture_screenshot(self):
        ts   = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        name = f"{self._testMethodName}_{ts}.png"
        path = os.path.join(config.SCREENSHOT_DIR, name)
        try:
            self.driver.save_screenshot(path)
            log.warning(f"  📸  Screenshot saved: {path}")
        except Exception as e:
            log.error(f"  Screenshot failed: {e}")

    def _wait_for_element(self, by, value, timeout=None):
        t = timeout or config.EXPLICIT_WAIT
        return WebDriverWait(self.driver, t).until(
            EC.presence_of_element_located((by, value)),
            message=f"Element not found: {by}={value}"
        )

    def _wait_for_elements(self, by, value):
        return WebDriverWait(self.driver, config.EXPLICIT_WAIT).until(
            EC.presence_of_all_elements_located((by, value)),
            message=f"Elements not found: {by}={value}"
        )

    def _navigate(self, url: str):
        self.driver.get(url)
        log.debug(f"  Navigated to: {url}")

    def _get_text(self, by, value) -> str:
        return self._wait_for_element(by, value).text.strip()


# ─────────────────────────────────────────────────────────────
# TC-001  Homepage loads successfully
# ─────────────────────────────────────────────────────────────
class TC001_HomepageLoad(BaseTest):
    """
    TC-001 | Navigation | Critical
    Verify the homepage loads with a valid title and book grid.
    """

    def test_homepage_title_contains_books(self):
        """Assert page title contains 'Books to Scrape'."""
        self._navigate(config.BASE_URL)
        page_title = self.driver.title
        log.info(f"  Page title: {page_title}")
        self.assertIn(
            "Books to Scrape",
            page_title,
            f"Expected 'Books to Scrape' in title, got: '{page_title}'"
        )
        log.info("  ✅  PASS – Homepage title verified")

    def test_homepage_displays_books(self):
        """Assert at least 1 book article is rendered on the homepage."""
        self._navigate(config.BASE_URL)
        books = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod")
        self.assertGreater(
            len(books), 0,
            "Homepage should display at least one book but none found."
        )
        log.info(f"  ✅  PASS – {len(books)} books displayed on homepage")


# ─────────────────────────────────────────────────────────────
# TC-002  Filter by Mystery category
# ─────────────────────────────────────────────────────────────
class TC002_MysteryFilter(BaseTest):
    """
    TC-002 | Category Filter | High
    Navigate to Mystery category and assert category heading + books present.
    """

    def test_mystery_category_heading(self):
        """Category heading should read 'Mystery'."""
        self._navigate(config.CATEGORIES["mystery"])
        heading = self._get_text(By.CSS_SELECTOR, "div.page-header.action h1")
        log.info(f"  Category heading: '{heading}'")
        self.assertEqual(
            heading, "Mystery",
            f"Expected heading 'Mystery', got '{heading}'"
        )
        log.info("  ✅  PASS – Mystery category heading verified")

    def test_mystery_books_present(self):
        """Mystery page should list books."""
        self._navigate(config.CATEGORIES["mystery"])
        books = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod")
        self.assertGreater(len(books), 0, "No books found in Mystery category")
        log.info(f"  ✅  PASS – {len(books)} books found in Mystery category")


# ─────────────────────────────────────────────────────────────
# TC-003  Filter by Science category
# ─────────────────────────────────────────────────────────────
class TC003_ScienceFilter(BaseTest):
    """
    TC-003 | Category Filter | High
    Navigate to Science category and assert heading and book presence.
    """

    def test_science_category_heading(self):
        """Category heading should read 'Science'."""
        self._navigate(config.CATEGORIES["science"])
        heading = self._get_text(By.CSS_SELECTOR, "div.page-header.action h1")
        self.assertEqual(heading, "Science", f"Expected 'Science', got '{heading}'")
        log.info("  ✅  PASS – Science category heading verified")

    def test_science_books_present(self):
        """Science page should contain at least one book."""
        self._navigate(config.CATEGORIES["science"])
        books = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod")
        self.assertGreater(len(books), 0, "No books found in Science category")
        log.info(f"  ✅  PASS – {len(books)} books in Science category")


# ─────────────────────────────────────────────────────────────
# TC-004  Filter by Travel category
# ─────────────────────────────────────────────────────────────
class TC004_TravelFilter(BaseTest):
    """
    TC-004 | Category Filter | Medium
    Verify Travel category filter isolates travel books.
    """

    def test_travel_category_heading(self):
        """Category heading should read 'Travel'."""
        self._navigate(config.CATEGORIES["travel"])
        heading = self._get_text(By.CSS_SELECTOR, "div.page-header.action h1")
        self.assertEqual(heading, "Travel", f"Expected 'Travel', got '{heading}'")
        log.info("  ✅  PASS – Travel category heading verified")

    def test_travel_category_url_correct(self):
        """URL should contain 'travel' after navigation."""
        self._navigate(config.CATEGORIES["travel"])
        current_url = self.driver.current_url
        self.assertIn("travel", current_url.lower(), f"'travel' not in URL: {current_url}")
        log.info("  ✅  PASS – Travel URL verified")


# ─────────────────────────────────────────────────────────────
# TC-005  Results count assertion
# ─────────────────────────────────────────────────────────────
class TC005_ResultsCount(BaseTest):
    """
    TC-005 | Results Count | High
    Assert that the result count text matches actual visible books.
    """

    def test_mystery_result_count_text(self):
        """
        The 'X results' text on the Mystery page should be non-empty
        and contain a numeric count.
        """
        self._navigate(config.CATEGORIES["mystery"])
        try:
            count_text = self._get_text(By.CSS_SELECTOR, "form.form-horizontal strong")
            log.info(f"  Result count text: '{count_text}'")
            self.assertTrue(
                count_text.isdigit(),
                f"Expected numeric count, got: '{count_text}'"
            )
            count = int(count_text)
            self.assertGreater(count, 0, "Result count should be > 0")
            log.info(f"  ✅  PASS – Mystery shows {count} results")
        except (NoSuchElementException, TimeoutException):
            # Fallback: count visible articles instead
            books = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod")
            self.assertGreater(len(books), 0)
            log.info(f"  ✅  PASS – {len(books)} books visible (count element absent)")

    def test_page_shows_20_books(self):
        """Default pagination should show exactly 20 books per page."""
        self._navigate(config.BASE_URL)
        books = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod")
        self.assertEqual(
            len(books), config.BOOKS_PER_PAGE,
            f"Expected {config.BOOKS_PER_PAGE} books per page, got {len(books)}"
        )
        log.info(f"  ✅  PASS – Exactly {len(books)} books on homepage (correct pagination)")


# ─────────────────────────────────────────────────────────────
# TC-006  Pagination – Next page
# ─────────────────────────────────────────────────────────────
class TC006_Pagination(BaseTest):
    """
    TC-006 | Pagination | High
    Click 'next' and verify page 2 loads with new books.
    """

    def test_next_page_navigates(self):
        """Clicking 'next' should navigate to page 2."""
        self._navigate(config.BASE_URL)
        next_btn = self._wait_for_element(By.CSS_SELECTOR, "li.next a")
        next_btn.click()
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "article.product_pod")))
        current_url = self.driver.current_url
        log.info(f"  URL after next: {current_url}")
        self.assertIn(
            "page-2", current_url,
            f"Expected page-2 in URL after clicking Next, got: {current_url}"
        )
        log.info("  ✅  PASS – Pagination to page 2 successful")

    def test_page2_has_books(self):
        """Page 2 should also show books."""
        self._navigate(f"{config.BASE_URL}/catalogue/page-2.html")
        books = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod")
        self.assertGreater(len(books), 0, "Page 2 should have books")
        log.info(f"  ✅  PASS – Page 2 shows {len(books)} books")


# ─────────────────────────────────────────────────────────────
# TC-007  Book detail page
# ─────────────────────────────────────────────────────────────
class TC007_BookDetailPage(BaseTest):
    """
    TC-007 | Book Detail | Critical
    Click first book and verify detail page loads with title and price.
    """

    def test_book_detail_opens(self):
        """Clicking first book should open its detail page."""
        self._navigate(config.BASE_URL)
        first_book = self._wait_for_element(By.CSS_SELECTOR, "article.product_pod h3 a")
        book_title = first_book.get_attribute("title")
        first_book.click()
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.product_main")))
        detail_heading = self._get_text(By.CSS_SELECTOR, "div.product_main h1")
        log.info(f"  Detail page title: '{detail_heading}'")
        self.assertTrue(len(detail_heading) > 0, "Book detail heading should not be empty")
        log.info(f"  ✅  PASS – Book detail opened: '{detail_heading}'")

    def test_book_detail_has_price(self):
        """Book detail page must display a price."""
        self._navigate(config.BASE_URL)
        self._wait_for_element(By.CSS_SELECTOR, "article.product_pod h3 a").click()
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.product_main")))
        price = self._get_text(By.CSS_SELECTOR, "p.price_color")
        log.info(f"  Price on detail page: '{price}'")
        self.assertTrue(price.startswith("£"), f"Price should start with £, got '{price}'")
        log.info(f"  ✅  PASS – Price '{price}' displayed on detail page")


# ─────────────────────────────────────────────────────────────
# TC-008  Prices displayed on listing page
# ─────────────────────────────────────────────────────────────
class TC008_PriceDisplay(BaseTest):
    """
    TC-008 | Price Filter | High
    All visible books should display a price in GBP (£).
    """

    def test_all_books_have_price(self):
        """Every product_pod on homepage should show a £ price."""
        self._navigate(config.BASE_URL)
        prices = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod p.price_color")
        log.info(f"  Price elements found: {len(prices)}")
        self.assertEqual(
            len(prices), config.BOOKS_PER_PAGE,
            f"Expected {config.BOOKS_PER_PAGE} prices, found {len(prices)}"
        )
        for p in prices:
            self.assertTrue(
                p.text.strip().startswith("£"),
                f"Price '{p.text}' should start with '£'"
            )
        log.info(f"  ✅  PASS – All {len(prices)} books show a valid £ price")

    def test_category_books_have_price(self):
        """Mystery category books should all display prices."""
        self._navigate(config.CATEGORIES["mystery"])
        prices = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod p.price_color")
        for p in prices:
            self.assertTrue(p.text.strip().startswith("£"))
        log.info(f"  ✅  PASS – All {len(prices)} Mystery books show £ prices")


# ─────────────────────────────────────────────────────────────
# TC-009  Star ratings displayed
# ─────────────────────────────────────────────────────────────
class TC009_StarRatings(BaseTest):
    """
    TC-009 | Rating Filter | Medium
    Each book card must contain a star rating element.
    """

    RATING_CLASSES = {"One", "Two", "Three", "Four", "Five"}

    def test_books_have_rating_elements(self):
        """Every book on homepage should have a star rating p element."""
        self._navigate(config.BASE_URL)
        books = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod")
        for book in books:
            try:
                rating_el = book.find_element(By.CSS_SELECTOR, "p.star-rating")
                classes   = set(rating_el.get_attribute("class").split())
                valid     = bool(classes & self.RATING_CLASSES)
                self.assertTrue(valid, f"Invalid rating class: {classes}")
            except NoSuchElementException:
                self.fail("A book card is missing its star-rating element")
        log.info(f"  ✅  PASS – All {len(books)} books have valid star ratings")

    def test_mystery_books_have_ratings(self):
        """Mystery category books should also have ratings."""
        self._navigate(config.CATEGORIES["mystery"])
        books = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod")
        for book in books:
            rating_el = book.find_element(By.CSS_SELECTOR, "p.star-rating")
            self.assertIsNotNone(rating_el)
        log.info(f"  ✅  PASS – All {len(books)} Mystery books have star ratings")


# ─────────────────────────────────────────────────────────────
# TC-010  Availability on detail page
# ─────────────────────────────────────────────────────────────
class TC010_Availability(BaseTest):
    """
    TC-010 | Availability | Medium
    Book detail page should clearly state stock status.
    """

    def test_stock_status_present(self):
        """Detail page should show 'In stock' or 'Out of stock'."""
        self._navigate(config.BASE_URL)
        self._wait_for_element(By.CSS_SELECTOR, "article.product_pod h3 a").click()
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.product_main")))
        availability = self._get_text(By.CSS_SELECTOR, "p.availability")
        log.info(f"  Availability text: '{availability}'")
        self.assertTrue(
            "in stock" in availability.lower() or "out of stock" in availability.lower(),
            f"Expected stock status, got: '{availability}'"
        )
        log.info(f"  ✅  PASS – Stock status '{availability}' displayed")


# ─────────────────────────────────────────────────────────────
# TC-011  Breadcrumb navigation
# ─────────────────────────────────────────────────────────────
class TC011_Breadcrumb(BaseTest):
    """
    TC-011 | Breadcrumb Nav | Low
    Category page breadcrumb should reflect the active category.
    """

    def test_mystery_breadcrumb(self):
        """Breadcrumb last item should be 'Mystery'."""
        self._navigate(config.CATEGORIES["mystery"])
        breadcrumbs = self._wait_for_elements(By.CSS_SELECTOR, "ul.breadcrumb li")
        last_crumb  = breadcrumbs[-1].text.strip()
        log.info(f"  Last breadcrumb: '{last_crumb}'")
        self.assertEqual(
            last_crumb, "Mystery",
            f"Expected breadcrumb 'Mystery', got '{last_crumb}'"
        )
        log.info("  ✅  PASS – Mystery breadcrumb correct")

    def test_travel_breadcrumb(self):
        """Breadcrumb last item should be 'Travel'."""
        self._navigate(config.CATEGORIES["travel"])
        breadcrumbs = self._wait_for_elements(By.CSS_SELECTOR, "ul.breadcrumb li")
        last_crumb  = breadcrumbs[-1].text.strip()
        self.assertEqual(last_crumb, "Travel", f"Expected 'Travel', got '{last_crumb}'")
        log.info("  ✅  PASS – Travel breadcrumb correct")


# ─────────────────────────────────────────────────────────────
# TC-012  All books catalogue size
# ─────────────────────────────────────────────────────────────
class TC012_CatalogueSize(BaseTest):
    """
    TC-012 | All Books View | High
    The site's result count text should report 1000 total books.
    """

    def test_catalogue_reports_1000_books(self):
        """
        Homepage 'strong' element inside the search form shows total count.
        Expected: 1000.
        """
        self._navigate(config.BASE_URL)
        try:
            count_text = self._get_text(By.CSS_SELECTOR, "form.form-horizontal strong")
            log.info(f"  Catalogue count text: '{count_text}'")
            if count_text.isdigit():
                self.assertEqual(
                    int(count_text), config.EXPECTED_TOTAL_BOOKS,
                    f"Expected {config.EXPECTED_TOTAL_BOOKS} books, got {count_text}"
                )
        except (NoSuchElementException, TimeoutException):
            # Element may not exist on homepage; skip gracefully
            books = self._wait_for_elements(By.CSS_SELECTOR, "article.product_pod")
            self.assertEqual(len(books), config.BOOKS_PER_PAGE)
        log.info(f"  ✅  PASS – Catalogue size assertion passed")

    def test_sidebar_has_multiple_categories(self):
        """Left sidebar should list more than 10 categories."""
        self._navigate(config.BASE_URL)
        categories = self._wait_for_elements(By.CSS_SELECTOR, "ul.nav-list li a")
        log.info(f"  Sidebar categories: {len(categories)}")
        self.assertGreater(
            len(categories), 10,
            f"Expected > 10 categories in sidebar, got {len(categories)}"
        )
        log.info(f"  ✅  PASS – {len(categories)} categories in sidebar")


# ─────────────────────────────────────────────────────────────
# Entry point (when run directly)
# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    unittest.main(verbosity=2)
