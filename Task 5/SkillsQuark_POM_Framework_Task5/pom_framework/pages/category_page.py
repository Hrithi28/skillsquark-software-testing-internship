# =============================================================
# pages/category_page.py  —  Category Page Object
# Skills Quark Internship | POM Framework Task 5
#
# Represents any filtered category view:
#   e.g. /catalogue/category/books/mystery_3/index.html
# =============================================================
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CategoryPage(BasePage):
    """
    Page Object for category listing pages.

    Extends BasePage with category-specific:
      - Heading / breadcrumb queries
      - Per-category book count
      - Multi-page navigation
      - Price and rating extraction within a category
    """

    # ── Locators ──────────────────────────────────────────────
    _CATEGORY_HEADING  = (By.CSS_SELECTOR,  "div.page-header.action h1")
    _BREADCRUMBS       = (By.CSS_SELECTOR,  "ul.breadcrumb li")
    _BOOK_CARDS        = (By.CSS_SELECTOR,  "article.product_pod")
    _BOOK_TITLES       = (By.CSS_SELECTOR,  "article.product_pod h3 a")
    _BOOK_PRICES       = (By.CSS_SELECTOR,  "article.product_pod p.price_color")
    _BOOK_RATINGS      = (By.CSS_SELECTOR,  "article.product_pod p.star-rating")
    _NEXT_BTN          = (By.CSS_SELECTOR,  "li.next a")
    _RESULT_COUNT_STRONG = (By.CSS_SELECTOR,"form.form-horizontal strong:first-child")

    # ── Actions ───────────────────────────────────────────────
    def open_category(self, url: str) -> "CategoryPage":
        """Navigate directly to a category URL."""
        self.open(url)
        self.log.info(f"Opened category page: {url}")
        return self

    def get_heading(self) -> str:
        """Return the H1 category heading text."""
        return self._get_text(self._CATEGORY_HEADING)

    def get_breadcrumbs(self) -> list[str]:
        """Return all breadcrumb labels as a list."""
        return [el.text.strip() for el in self._find_all(self._BREADCRUMBS)]

    def get_active_breadcrumb(self) -> str:
        """Return the last (active) breadcrumb text."""
        crumbs = self.get_breadcrumbs()
        return crumbs[-1] if crumbs else ""

    def get_book_count(self) -> int:
        """Count of book cards on the current category page."""
        return len(self._find_all(self._BOOK_CARDS))

    def get_all_prices(self) -> list[str]:
        """Return list of price strings for current page."""
        return [el.text.strip() for el in self._find_all(self._BOOK_PRICES)]

    def all_prices_have_currency(self, symbol: str = "£") -> bool:
        """Assert every price starts with the expected currency symbol."""
        return all(p.startswith(symbol) for p in self.get_all_prices())

    def get_all_ratings(self) -> list[str]:
        """Return rating labels (One–Five) for each book on the page."""
        ratings = []
        for el in self._find_all(self._BOOK_RATINGS):
            classes = set(el.get_attribute("class").split())
            known   = {"One", "Two", "Three", "Four", "Five"}
            match   = classes & known
            ratings.append(match.pop() if match else "Unknown")
        return ratings

    def all_ratings_valid(self) -> bool:
        """Return True if every book card has a known rating class."""
        return all(r != "Unknown" for r in self.get_all_ratings())

    def has_next_page(self) -> bool:
        return self._is_displayed(self._NEXT_BTN)

    def go_to_next_page(self) -> "CategoryPage":
        self._click(self._NEXT_BTN)
        self.log.info("Navigated to next page")
        return self

    def get_result_count_text(self) -> str:
        """Return the raw result-count text from the form strong element."""
        try:
            return self._get_text(self._RESULT_COUNT_STRONG)
        except Exception:
            return ""

    def is_url_containing(self, fragment: str) -> bool:
        """Return True if current URL contains the given fragment."""
        return fragment.lower() in self.get_current_url().lower()

    def get_book_titles(self) -> list[str]:
        """Return title attributes of all book cards."""
        return [
            el.get_attribute("title")
            for el in self._find_all(self._BOOK_TITLES)
        ]
