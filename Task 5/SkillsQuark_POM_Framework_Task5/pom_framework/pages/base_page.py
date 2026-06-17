# =============================================================
# pages/base_page.py  —  Base Page Object
# Skills Quark Internship | POM Framework Task 5
#
# Every Page Object inherits from BasePage.
# Contains ONLY generic browser interactions — no selectors
# specific to any one page belong here.
#
# POM Principle: Page Objects expose ACTIONS and QUERIES,
# not raw Selenium calls. Test code never touches By/find_element.
# =============================================================
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selenium.webdriver.common.by      import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions        import NoSuchElementException

from utils.wait_helper  import WaitHelper
from utils.screenshot   import capture
from utils.logger       import get_logger
from config.config      import EXPLICIT_WAIT


class BasePage:
    """
    Abstract base class for all Page Objects.

    Provides:
      - Navigation helpers  (open, get_title, get_url, go_back)
      - Element interactions (click, type, get_text, is_displayed)
      - Wait delegation     (via WaitHelper)
      - Screenshot support  (on demand or on failure)
      - Logging             (unified logger for all subclasses)

    Convention:
      - Locators are defined as class-level tuples: (By.X, "selector")
      - Public methods describe USER ACTIONS in plain English
      - Private/protected helpers are prefixed with _
    """

    def __init__(self, driver):
        self.driver  = driver
        self.wait    = WaitHelper
        self.log     = get_logger(self.__class__.__name__)
        self.actions = ActionChains(driver)

    # ── Navigation ────────────────────────────────────────────
    def open(self, url: str) -> "BasePage":
        """Navigate to a URL and return self for fluent chaining."""
        self.log.info(f"Navigating to: {url}")
        self.driver.get(url)
        return self

    def get_title(self) -> str:
        return self.driver.title

    def get_current_url(self) -> str:
        return self.driver.current_url

    def go_back(self) -> "BasePage":
        self.driver.back()
        return self

    def refresh(self) -> "BasePage":
        self.driver.refresh()
        return self

    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_element(self, element):
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    # ── Element interactions ───────────────────────────────────
    def _find(self, locator: tuple):
        """Find element with explicit wait."""
        by, value = locator
        return self.wait.until_visible(self.driver, by, value)

    def _find_all(self, locator: tuple) -> list:
        """Find all elements with explicit wait."""
        by, value = locator
        return self.wait.until_all_present(self.driver, by, value)

    def _click(self, locator: tuple) -> "BasePage":
        """Wait for element to be clickable then click."""
        by, value = locator
        el = self.wait.until_clickable(self.driver, by, value)
        self.log.debug(f"Clicking: {by}='{value}'")
        el.click()
        return self

    def _type(self, locator: tuple, text: str,
               clear_first: bool = True) -> "BasePage":
        """Clear field and type text."""
        el = self._find(locator)
        if clear_first:
            el.clear()
        el.send_keys(text)
        self.log.debug(f"Typed '{text}' into {locator[1]}")
        return self

    def _get_text(self, locator: tuple) -> str:
        return self._find(locator).text.strip()

    def _get_attribute(self, locator: tuple, attr: str) -> str:
        return self._find(locator).get_attribute(attr) or ""

    def _is_displayed(self, locator: tuple, timeout: int = 3) -> bool:
        by, value = locator
        return self.wait.is_present(self.driver, by, value, timeout)

    # ── Screenshot ─────────────────────────────────────────────
    def take_screenshot(self, name: str = "") -> str:
        label = name or self.__class__.__name__
        return capture(self.driver, label)
