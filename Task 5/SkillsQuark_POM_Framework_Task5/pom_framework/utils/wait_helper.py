# =============================================================
# utils/wait_helper.py  —  Explicit-Wait Utilities
# Skills Quark Internship | POM Framework Task 5
#
# Thin wrappers around WebDriverWait so Page Objects never
# call time.sleep() and always use condition-based waits.
# =============================================================
from selenium.webdriver.support.ui        import WebDriverWait
from selenium.webdriver.support           import expected_conditions as EC
from selenium.webdriver.common.by         import By
from selenium.common.exceptions           import TimeoutException
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.config import EXPLICIT_WAIT


class WaitHelper:
    """
    Provides static helper methods for common WebDriverWait patterns.

    All methods accept an optional timeout (seconds); default from config.
    """

    @staticmethod
    def until_visible(driver, by: str, value: str, timeout: int = EXPLICIT_WAIT):
        """Wait until element is visible in DOM and return it."""
        return WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located((by, value)),
            message=f"Element not visible: {by}='{value}'"
        )

    @staticmethod
    def until_present(driver, by: str, value: str, timeout: int = EXPLICIT_WAIT):
        """Wait until element exists in DOM (may not be visible)."""
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by, value)),
            message=f"Element not present: {by}='{value}'"
        )

    @staticmethod
    def until_all_present(driver, by: str, value: str, timeout: int = EXPLICIT_WAIT):
        """Wait until all matching elements are present and return list."""
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_all_elements_located((by, value)),
            message=f"Elements not present: {by}='{value}'"
        )

    @staticmethod
    def until_clickable(driver, by: str, value: str, timeout: int = EXPLICIT_WAIT):
        """Wait until element is clickable and return it."""
        return WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((by, value)),
            message=f"Element not clickable: {by}='{value}'"
        )

    @staticmethod
    def until_text_present(driver, by: str, value: str,
                           text: str, timeout: int = EXPLICIT_WAIT) -> bool:
        """Wait until element contains expected text."""
        return WebDriverWait(driver, timeout).until(
            EC.text_to_be_present_in_element((by, value), text),
            message=f"Text '{text}' not found in {by}='{value}'"
        )

    @staticmethod
    def until_url_contains(driver, fragment: str,
                           timeout: int = EXPLICIT_WAIT) -> bool:
        """Wait until current URL contains a given string fragment."""
        return WebDriverWait(driver, timeout).until(
            EC.url_contains(fragment),
            message=f"URL does not contain '{fragment}'"
        )

    @staticmethod
    def until_title_contains(driver, title: str,
                             timeout: int = EXPLICIT_WAIT) -> bool:
        """Wait until page title contains expected text."""
        return WebDriverWait(driver, timeout).until(
            EC.title_contains(title),
            message=f"Title does not contain '{title}'"
        )

    @staticmethod
    def is_present(driver, by: str, value: str,
                   timeout: int = 3) -> bool:
        """
        Non-throwing check: return True if element appears within timeout.
        Useful for conditional branching in Page Objects.
        """
        try:
            WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return True
        except TimeoutException:
            return False
