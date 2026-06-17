# =============================================================
# pages/home_page.py  —  Home Page Object
# Skills Quark Internship | POM Framework Task 5
#
# Encapsulates ALL interactions with the homepage of
# books.toscrape.com.  Tests never query the DOM directly;
# they call methods on this object instead.
# =============================================================
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config   import BASE_URL


class HomePage(BasePage):
    """
    Page Object for http://books.toscrape.com (homepage).

    Locators:
        All CSS/XPath selectors are defined here as class constants.
        If the site changes a selector, only this file needs updating.

    Exposed Actions:
        open_home()           → navigate to homepage
        get_page_title()      → return <title> text
        get_book_count()      → count of book cards on page
        get_all_prices()      → list of price strings
        get_all_ratings()     → list of rating class names
        click_next_page()     → go to page 2
        click_category(name)  → click sidebar category link
        get_sidebar_categories() → list of category names
    """

    # ── Locators ──────────────────────────────────────────────
    _BOOK_CARDS        = (By.CSS_SELECTOR, "article.product_pod")
    _BOOK_TITLES       = (By.CSS_SELECTOR, "article.product_pod h3 a")
    _BOOK_PRICES       = (By.CSS_SELECTOR, "article.product_pod p.price_color")
    _BOOK_RATINGS      = (By.CSS_SELECTOR, "article.product_pod p.star-rating")
    _NEXT_BTN          = (By.CSS_SELECTOR, "li.next a")
    _PREV_BTN          = (By.CSS_SELECTOR, "li.previous a")
    _SIDEBAR_CATS      = (By.CSS_SELECTOR, "ul.nav-list li a")
    _PAGE_HEADER       = (By.CSS_SELECTOR, "div.page-header h1")
    _RESULT_COUNT      = (By.CSS_SELECTOR, "form.form-horizontal strong:first-child")

    # ── Actions ───────────────────────────────────────────────
    def open_home(self) -> "HomePage":
        """Navigate to the homepage and return self."""
        self.open(BASE_URL)
        self.log.info("Opened HomePage")
        return self

    def get_page_title(self) -> str:
        """Return browser tab title."""
        return self.get_title()

    def get_book_cards(self) -> list:
        """Return all product_pod WebElements on the page."""
        return self._find_all(self._BOOK_CARDS)

    def get_book_count(self) -> int:
        """Return count of book cards rendered on the current page."""
        return len(self.get_book_cards())

    def get_all_prices(self) -> list[str]:
        """Return list of price strings (e.g. ['£12.34', ...])."""
        return [el.text.strip() for el in self._find_all(self._BOOK_PRICES)]

    def get_all_ratings(self) -> list[str]:
        """
        Return list of rating class names (e.g. ['Three', 'One', ...]).
        Rating is encoded as a CSS class on the star-rating element.
        """
        ratings = []
        for el in self._find_all(self._BOOK_RATINGS):
            classes = set(el.get_attribute("class").split())
            known   = {"One", "Two", "Three", "Four", "Five"}
            match   = classes & known
            ratings.append(match.pop() if match else "Unknown")
        return ratings

    def get_first_book_title(self) -> str:
        """Return the title attribute of the first book card."""
        first = self._find_all(self._BOOK_TITLES)[0]
        return first.get_attribute("title")

    def click_first_book(self) -> "HomePage":
        """Click the first book card title link."""
        books = self._find_all(self._BOOK_TITLES)
        books[0].click()
        self.log.info("Clicked first book")
        return self

    def has_next_button(self) -> bool:
        """Return True if a 'next' pagination button is present."""
        return self._is_displayed(self._NEXT_BTN)

    def has_prev_button(self) -> bool:
        """Return True if a 'previous' pagination button is present."""
        return self._is_displayed(self._PREV_BTN)

    def click_next_page(self) -> "HomePage":
        """Click the 'next' pagination button."""
        self._click(self._NEXT_BTN)
        self.log.info("Clicked Next Page")
        return self

    def get_sidebar_categories(self) -> list[str]:
        """Return list of category names from the left sidebar."""
        return [el.text.strip() for el in self._find_all(self._SIDEBAR_CATS)]

    def click_category(self, category_name: str) -> "HomePage":
        """
        Click a category link by its visible text.

        Args:
            category_name: Exact visible text e.g. 'Mystery'
        """
        cats = self._find_all(self._SIDEBAR_CATS)
        for cat in cats:
            if cat.text.strip() == category_name:
                cat.click()
                self.log.info(f"Clicked category: {category_name}")
                return self
        raise ValueError(f"Category '{category_name}' not found in sidebar")

    def get_result_count(self) -> int:
        """
        Return the numeric result count shown in the page form.
        Returns 0 if the element is absent.
        """
        try:
            text = self._get_text(self._RESULT_COUNT)
            return int(text) if text.isdigit() else 0
        except Exception:
            return 0
