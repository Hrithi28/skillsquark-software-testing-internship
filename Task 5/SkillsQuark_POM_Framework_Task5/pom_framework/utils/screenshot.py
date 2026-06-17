# =============================================================
# utils/screenshot.py  —  Screenshot Helper
# Skills Quark Internship | POM Framework Task 5
# =============================================================
import os
import datetime
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.config import SCREENSHOT_DIR
from utils.logger import get_logger

log = get_logger("screenshot")


def capture(driver, name: str = "screenshot") -> str:
    """
    Capture a screenshot and save to SCREENSHOT_DIR.

    Args:
        driver: Active WebDriver instance
        name:   Base filename (timestamp appended automatically)

    Returns:
        Absolute path to the saved screenshot, or empty string on failure.
    """
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    ts   = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in name)
    path = os.path.join(SCREENSHOT_DIR, f"{safe}_{ts}.png")
    try:
        driver.save_screenshot(path)
        log.info(f"Screenshot saved → {path}")
        return path
    except Exception as exc:
        log.error(f"Screenshot failed: {exc}")
        return ""
