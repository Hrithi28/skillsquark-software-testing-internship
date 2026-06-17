#!/usr/bin/env python3
# =============================================================
# tests/test_runner.py — Test Runner + HTML Report Generator
# Skills Quark Internship | Selenium Automation Task 2
# =============================================================
"""
Run this file to execute all test cases and produce:
  - reports/test_report.html   (human-readable HTML report)
  - reports/test_run.log       (detailed execution log)
  - screenshots/*.png          (auto-captured on failure)

Usage:
    python tests/test_runner.py
"""

import sys
import os
import unittest
import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from utils.logger import get_logger

log = get_logger("test_runner")

# ── Try to import HtmlTestRunner; fall back to plain text ────
try:
    import HtmlTestRunner
    HTML_AVAILABLE = True
except ImportError:
    HTML_AVAILABLE = False
    log.warning("HtmlTestRunner not installed. Run: pip install html-testRunner")
    log.warning("Falling back to standard text output.")

# ── Import all test classes ──────────────────────────────────
from tests.test_search_filter import (
    TC001_HomepageLoad,
    TC002_MysteryFilter,
    TC003_ScienceFilter,
    TC004_TravelFilter,
    TC005_ResultsCount,
    TC006_Pagination,
    TC007_BookDetailPage,
    TC008_PriceDisplay,
    TC009_StarRatings,
    TC010_Availability,
    TC011_Breadcrumb,
    TC012_CatalogueSize,
)


def build_suite() -> unittest.TestSuite:
    """Assemble the full test suite in execution order."""
    loader = unittest.TestLoader()
    suite  = unittest.TestSuite()

    test_classes = [
        TC001_HomepageLoad,
        TC002_MysteryFilter,
        TC003_ScienceFilter,
        TC004_TravelFilter,
        TC005_ResultsCount,
        TC006_Pagination,
        TC007_BookDetailPage,
        TC008_PriceDisplay,
        TC009_StarRatings,
        TC010_Availability,
        TC011_Breadcrumb,
        TC012_CatalogueSize,
    ]

    for cls in test_classes:
        suite.addTests(loader.loadTestsFromTestCase(cls))

    return suite


def run() -> int:
    """Execute the suite and return exit code (0=all pass, 1=failures)."""
    os.makedirs(config.REPORT_DIR, exist_ok=True)
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log.info("=" * 60)
    log.info("  SKILLS QUARK INTERNSHIP – Selenium Automation Task 2")
    log.info(f"  Target: {config.BASE_URL}")
    log.info(f"  Run at: {ts}")
    log.info("=" * 60)

    suite = build_suite()

    if HTML_AVAILABLE:
        report_title = "Selenium Test Report – Search & Filter Automation"
        runner = HtmlTestRunner.HTMLTestRunner(
            output=config.REPORT_DIR,
            report_title=report_title,
            report_name="test_report",
            descriptions=True,
            verbosity=2,
            combine_reports=True,
            add_timestamp=False,
        )
    else:
        runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)

    result = runner.run(suite)

    # ── Summary ───────────────────────────────────────────────
    total   = result.testsRun
    failed  = len(result.failures) + len(result.errors)
    passed  = total - failed
    skipped = len(result.skipped)

    log.info("")
    log.info("=" * 60)
    log.info("  TEST EXECUTION SUMMARY")
    log.info(f"  Total   : {total}")
    log.info(f"  Passed  : {passed}")
    log.info(f"  Failed  : {len(result.failures)}")
    log.info(f"  Errors  : {len(result.errors)}")
    log.info(f"  Skipped : {skipped}")
    log.info(f"  Pass Rate: {round(passed/total*100 if total else 0, 1)}%")
    log.info("=" * 60)

    if HTML_AVAILABLE:
        log.info(f"  📄  HTML report: {config.REPORT_DIR}/test_report.html")
    log.info(f"  📋  Log file  : {config.REPORT_DIR}/test_run.log")
    if failed:
        log.info(f"  📸  Screenshots: {config.SCREENSHOT_DIR}/")

    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(run())
