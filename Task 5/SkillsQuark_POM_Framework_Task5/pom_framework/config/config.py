# =============================================================
# config/config.py  —  Central Framework Configuration
# Skills Quark Internship | POM Framework Task 5
# =============================================================
import os

# ── Application Under Test ────────────────────────────────────
BASE_URL          = "http://books.toscrape.com"
CATALOGUE_URL     = f"{BASE_URL}/catalogue/page-1.html"
MYSTERY_URL       = f"{BASE_URL}/catalogue/category/books/mystery_3/index.html"
TRAVEL_URL        = f"{BASE_URL}/catalogue/category/books/travel_2/index.html"
SCIENCE_URL       = f"{BASE_URL}/catalogue/category/books/science_22/index.html"

# ── WebDriver Settings ────────────────────────────────────────
BROWSER           = os.getenv("BROWSER", "chrome")   # chrome | firefox
HEADLESS          = os.getenv("HEADLESS", "true").lower() == "true"
IMPLICIT_WAIT     = 10
EXPLICIT_WAIT     = 15
PAGE_LOAD_TIMEOUT = 30
WINDOW_SIZE       = (1920, 1080)

# ── Paths ─────────────────────────────────────────────────────
ROOT_DIR        = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR      = os.path.join(ROOT_DIR, "reports")
SCREENSHOT_DIR  = os.path.join(ROOT_DIR, "screenshots")
ALLURE_DIR      = os.path.join(ROOT_DIR, "allure-results")

# ── Test Data ─────────────────────────────────────────────────
BOOKS_PER_PAGE   = 20
TOTAL_BOOKS      = 1000
VALID_CATEGORIES = [
    "Travel", "Mystery", "Historical Fiction", "Sequential Art",
    "Classics", "Philosophy", "Romance", "Health", "Crime",
    "Sequential Art", "Business", "Science"
]
VALID_RATINGS    = {"One", "Two", "Three", "Four", "Five"}

# ── Retry / Resilience ────────────────────────────────────────
MAX_RETRIES      = 2
RETRY_DELAY      = 1.0    # seconds between retries
