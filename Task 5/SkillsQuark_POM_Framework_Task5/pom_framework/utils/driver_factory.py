# =============================================================
# utils/driver_factory.py  —  WebDriver Factory
# Skills Quark Internship | POM Framework Task 5
#
# Centralised driver creation following the Factory pattern.
# Supports Chrome and Firefox; headless or headed mode.
# All tests share this single entry point — never instantiate
# webdriver.Chrome() directly in test code.
# =============================================================
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selenium import webdriver
from selenium.webdriver.chrome.service  import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options  import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome  import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from config.config import (
    BROWSER, HEADLESS, IMPLICIT_WAIT, PAGE_LOAD_TIMEOUT, WINDOW_SIZE
)


class DriverFactory:
    """
    Factory class for creating and configuring WebDriver instances.

    Usage:
        driver = DriverFactory.get_driver()
        driver = DriverFactory.get_driver(browser="firefox", headless=False)
    """

    @staticmethod
    def get_driver(
        browser: str  = BROWSER,
        headless: bool = HEADLESS,
    ) -> webdriver.Remote:
        """
        Create and return a configured WebDriver instance.

        Args:
            browser  (str):  "chrome" or "firefox"
            headless (bool): Run without UI (default from config/env)

        Returns:
            webdriver instance ready for use

        Raises:
            ValueError: if an unsupported browser name is given
        """
        browser = browser.lower().strip()

        if browser == "chrome":
            driver = DriverFactory._build_chrome(headless)
        elif browser in ("firefox", "gecko"):
            driver = DriverFactory._build_firefox(headless)
        else:
            raise ValueError(
                f"Unsupported browser '{browser}'. "
                "Choose 'chrome' or 'firefox'."
            )

        driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        driver.implicitly_wait(IMPLICIT_WAIT)
        driver.set_window_size(*WINDOW_SIZE)
        return driver

    # ── private builders ──────────────────────────────────────
    @staticmethod
    def _build_chrome(headless: bool) -> webdriver.Chrome:
        opts = ChromeOptions()
        if headless:
            opts.add_argument("--headless=new")
        opts.add_argument("--no-sandbox")
        opts.add_argument("--disable-dev-shm-usage")
        opts.add_argument("--disable-gpu")
        opts.add_argument("--disable-extensions")
        opts.add_argument("--disable-infobars")
        opts.add_argument("--disable-notifications")
        opts.add_argument(f"--window-size={WINDOW_SIZE[0]},{WINDOW_SIZE[1]}")
        opts.add_argument(
            "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
        service = ChromeService(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=opts)

    @staticmethod
    def _build_firefox(headless: bool) -> webdriver.Firefox:
        opts = FirefoxOptions()
        if headless:
            opts.add_argument("--headless")
        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(service=service, options=opts)
