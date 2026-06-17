# =============================================================
# tests/conftest.py  —  Shared pytest Fixtures
# Skills Quark Internship | POM Framework Task 5
#
# conftest.py is auto-loaded by pytest.  Fixtures defined here
# are available to ALL test files without any import.
#
# Fixture scopes:
#   "session"  → driver created once for the entire test run
#   "class"    → driver created once per test class
#   "function" → driver created for each individual test (default)
# =============================================================
import os
import sys
import pytest
import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.driver_factory import DriverFactory
from utils.screenshot     import capture
from utils.logger         import get_logger
from pages.home_page        import HomePage
from pages.category_page    import CategoryPage
from pages.book_detail_page import BookDetailPage
from config.config          import REPORT_DIR

log = get_logger("conftest")


# ── Driver fixture (class-scoped = one browser per test class) ─
@pytest.fixture(scope="class")
def driver():
    """
    Provide a WebDriver instance for each test class.
    Teardown: quit the driver after all tests in the class complete.
    """
    log.info("=" * 55)
    log.info("  Creating WebDriver (class scope)")
    drv = DriverFactory.get_driver()
    yield drv
    log.info("  Quitting WebDriver")
    drv.quit()


# ── Page Object fixtures ────────────────────────────────────────
@pytest.fixture(scope="class")
def home_page(driver):
    """Return a HomePage instance backed by the shared driver."""
    return HomePage(driver)


@pytest.fixture(scope="class")
def category_page(driver):
    """Return a CategoryPage instance backed by the shared driver."""
    return CategoryPage(driver)


@pytest.fixture(scope="class")
def detail_page(driver):
    """Return a BookDetailPage instance backed by the shared driver."""
    return BookDetailPage(driver)


# ── Screenshot on failure ───────────────────────────────────────
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    pytest hook: capture screenshot automatically when a test FAILS.
    The screenshot path is attached to the HTML report as an extra.
    """
    outcome = yield
    rep     = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            ts   = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            name = f"FAIL_{item.name}_{ts}"
            path = capture(driver, name)
            if path and hasattr(rep, "extras"):
                import pytest_html
                rep.extras = getattr(rep, "extras", [])
                rep.extras.append(pytest_html.extras.image(path))
                rep.extras.append(pytest_html.extras.url(driver.current_url))


# ── HTML report title ───────────────────────────────────────────
def pytest_html_report_title(report):
    report.title = "POM Framework — Skills Quark Internship Task 5"


# ── Session header in report ────────────────────────────────────
def pytest_configure(config):
    os.makedirs(REPORT_DIR, exist_ok=True)
