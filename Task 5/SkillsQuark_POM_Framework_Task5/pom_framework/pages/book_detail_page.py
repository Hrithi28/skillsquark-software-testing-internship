# =============================================================
# pages/book_detail_page.py  —  Book Detail Page Object
# Skills Quark Internship | POM Framework Task 5
#
# Represents the individual book detail page:
#   e.g. /catalogue/a-light-in-the-attic_1000/index.html
# =============================================================
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class BookDetailPage(BasePage):
    """
    Page Object for book detail pages.

    Exposes:
        get_title()          → book title from H1
        get_price()          → price string with currency
        get_availability()   → stock status text
        get_rating()         → rating label (One–Five)
        get_description()    → product description paragraph
        get_upc()            → UPC code from product table
        get_breadcrumbs()    → list of breadcrumb labels
        is_in_stock()        → bool
    """

    # ── Locators ──────────────────────────────────────────────
    _TITLE        = (By.CSS_SELECTOR, "div.product_main h1")
    _PRICE        = (By.CSS_SELECTOR, "div.product_main p.price_color")
    _AVAILABILITY = (By.CSS_SELECTOR, "div.product_main p.availability")
    _RATING       = (By.CSS_SELECTOR, "div.product_main p.star-rating")
    _DESCRIPTION  = (By.CSS_SELECTOR, "div#product_description ~ p")
    _BREADCRUMBS  = (By.CSS_SELECTOR, "ul.breadcrumb li")
    _TABLE_ROWS   = (By.CSS_SELECTOR, "table.table.table-striped tr")
    _ADD_TO_CART  = (By.CSS_SELECTOR, "button.btn-add-to-basket")

    # ── Actions ───────────────────────────────────────────────
    def get_title(self) -> str:
        """Return the book title from the H1 element."""
        return self._get_text(self._TITLE)

    def get_price(self) -> str:
        """Return price string including currency symbol."""
        return self._get_text(self._PRICE)

    def price_starts_with_currency(self, symbol: str = "£") -> bool:
        return self.get_price().startswith(symbol)

    def get_availability(self) -> str:
        """Return stock status text (e.g. 'In stock')."""
        return self._get_text(self._AVAILABILITY)

    def is_in_stock(self) -> bool:
        """Return True if 'In stock' in availability text."""
        return "in stock" in self.get_availability().lower()

    def get_rating(self) -> str:
        """
        Return rating label ('One'–'Five').
        Reads the CSS class on the star-rating element.
        """
        el      = self._find(self._RATING)
        classes = set(el.get_attribute("class").split())
        known   = {"One", "Two", "Three", "Four", "Five"}
        match   = classes & known
        return match.pop() if match else "Unknown"

    def get_description(self) -> str:
        """Return product description text."""
        try:
            return self._get_text(self._DESCRIPTION)
        except Exception:
            return ""

    def get_breadcrumbs(self) -> list[str]:
        return [el.text.strip() for el in self._find_all(self._BREADCRUMBS)]

    def get_active_breadcrumb(self) -> str:
        crumbs = self.get_breadcrumbs()
        return crumbs[-1] if crumbs else ""

    def get_table_data(self) -> dict:
        """
        Parse the product info table into a dict.
        Keys: UPC, Product Type, Price (excl. tax), etc.
        """
        data = {}
        try:
            rows = self._find_all(self._TABLE_ROWS)
            for row in rows:
                cells = row.find_elements(__import__(
                    'selenium.webdriver.common.by', fromlist=['By']
                ).By.TAG_NAME, "td")
                if len(cells) == 2:
                    data[cells[0].text.strip()] = cells[1].text.strip()
        except Exception:
            pass
        return data

    def get_upc(self) -> str:
        """Return UPC code from the product table."""
        return self.get_table_data().get("UPC", "")

    def has_add_to_basket_button(self) -> bool:
        return self._is_displayed(self._ADD_TO_CART)

    def get_title_from_breadcrumb(self) -> str:
        """Return book name as shown in breadcrumb (may differ from H1)."""
        return self.get_active_breadcrumb()
