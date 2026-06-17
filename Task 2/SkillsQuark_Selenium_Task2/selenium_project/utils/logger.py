# =============================================================
# utils/logger.py — Logging Utility
# Skills Quark Internship | Selenium Automation Task 2
# =============================================================
import logging
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

os.makedirs(config.REPORT_DIR,     exist_ok=True)
os.makedirs(config.SCREENSHOT_DIR, exist_ok=True)

def get_logger(name: str = "selenium_tests") -> logging.Logger:
    """Return a configured logger that writes to console and file."""
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger          # already configured

    logger.setLevel(logging.DEBUG)
    fmt = logging.Formatter(
        fmt="%(asctime)s  [%(levelname)-8s]  %(name)s :: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Console handler
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    # File handler
    log_path = os.path.join(config.REPORT_DIR, "test_run.log")
    fh = logging.FileHandler(log_path, mode="a", encoding="utf-8")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    return logger
