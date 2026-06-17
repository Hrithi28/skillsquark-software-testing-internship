# =============================================================
# config.py — Central Configuration
# Skills Quark Internship | Selenium Automation Task 2
# =============================================================

# ── Target Application ────────────────────────────────────────
BASE_URL        = "http://books.toscrape.com"
CATALOGUE_URL   = f"{BASE_URL}/catalogue/"

# ── Category URLs (relative to BASE_URL) ─────────────────────
CATEGORIES = {
    "mystery":   f"{BASE_URL}/catalogue/category/books/mystery_3/index.html",
    "science":   f"{BASE_URL}/catalogue/category/books/science_22/index.html",
    "travel":    f"{BASE_URL}/catalogue/category/books/travel_2/index.html",
    "all":       f"{BASE_URL}/catalogue/page-1.html",
}

# ── WebDriver Settings ────────────────────────────────────────
IMPLICIT_WAIT   = 10          # seconds
EXPLICIT_WAIT   = 15          # seconds for WebDriverWait
PAGE_LOAD_TIMEOUT = 30        # seconds

# ── Report & Screenshot Paths ─────────────────────────────────
import os
BASE_DIR        = os.path.dirname(os.path.abspath(__file__))
REPORT_DIR      = os.path.join(BASE_DIR, "reports")
SCREENSHOT_DIR  = os.path.join(BASE_DIR, "screenshots")

# ── Expected Values (assertions) ─────────────────────────────
EXPECTED_TITLE          = "All products"
EXPECTED_MYSTERY_COUNT  = 32      # books in Mystery category
EXPECTED_TOTAL_BOOKS    = 1000    # total catalogue size
BOOKS_PER_PAGE          = 20      # default pagination size
