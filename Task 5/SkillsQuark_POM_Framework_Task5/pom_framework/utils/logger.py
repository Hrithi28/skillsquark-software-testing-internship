# =============================================================
# utils/logger.py  —  Centralised Logging
# Skills Quark Internship | POM Framework Task 5
# =============================================================
import logging
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.config import REPORT_DIR, SCREENSHOT_DIR, ALLURE_DIR

for d in (REPORT_DIR, SCREENSHOT_DIR, ALLURE_DIR):
    os.makedirs(d, exist_ok=True)


def get_logger(name: str = "pom_framework") -> logging.Logger:
    """Return a configured logger that writes to console + file."""
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)
    fmt = logging.Formatter(
        "%(asctime)s  [%(levelname)-8s]  %(name)s :: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.INFO)
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    log_path = os.path.join(REPORT_DIR, "framework.log")
    fh = logging.FileHandler(log_path, mode="a", encoding="utf-8")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    return logger
