# =============================================================
# utils/driver_setup.py — WebDriver Factory
# Skills Quark Internship | Selenium Automation Task 2
# =============================================================
"""
Creates and returns a configured Chrome WebDriver instance.
Supports both headless (CI/CD) and headed (local debug) modes.
Uses webdriver-manager to auto-download the correct ChromeDriver.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import config


def get_driver(headless: bool = True) -> webdriver.Chrome:
    """
    Create and return a configured Chrome WebDriver.

    Args:
        headless (bool): Run browser without UI. Default True (CI-friendly).

    Returns:
        webdriver.Chrome: Configured driver instance.
    """
    chrome_options = Options()

    if headless:
        chrome_options.add_argument("--headless=new")       # Chrome 112+ headless mode
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")

    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--disable-infobars")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    )

    # Auto-download matching ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver  = webdriver.Chrome(service=service, options=chrome_options)

    driver.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)
    driver.implicitly_wait(config.IMPLICIT_WAIT)

    return driver
