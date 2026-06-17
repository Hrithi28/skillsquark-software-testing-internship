# Page Object Model (POM) Framework
## Skills Quark Internship | Software Testing Task 5

---

## What Is POM?

**Page Object Model** is a design pattern where each web page (or significant component)
is represented as a Python class. The class:
- Holds all **locators** (CSS selectors, XPaths) for that page
- Exposes **action methods** that describe what a user can do
- **Hides Selenium** from the test code entirely

**Benefits:**
| Without POM | With POM |
|---|---|
| Locators scattered across test files | All locators in one place per page |
| Duplication across tests | Reusable methods called from many tests |
| Selenium calls in test code | Tests read like plain English |
| Brittle: one selector change breaks 20 tests | One selector change fixes 20 tests |

---

## Project Structure

```
pom_framework/
│
├── config/
│   └── config.py              ← All URLs, timeouts, env settings
│
├── pages/                     ← PAGE OBJECTS (POM layer)
│   ├── base_page.py           ← Parent class with shared interactions
│   ├── home_page.py           ← books.toscrape.com homepage
│   ├── category_page.py       ← Category filter pages
│   └── book_detail_page.py    ← Individual book detail pages
│
├── tests/                     ← TEST LAYER (calls Page Objects only)
│   ├── conftest.py            ← Shared pytest fixtures + hooks
│   ├── test_home_page.py      ← 8 tests for HomePage
│   ├── test_category_page.py  ← 10 tests for CategoryPage
│   ├── test_book_detail_page.py ← 6 tests for BookDetailPage
│   └── test_e2e_workflow.py   ← 5 end-to-end multi-page tests
│
├── utils/
│   ├── driver_factory.py      ← Chrome/Firefox WebDriver factory
│   ├── wait_helper.py         ← Explicit wait wrappers
│   ├── screenshot.py          ← Auto-capture on failure
│   └── logger.py              ← Unified logging
│
├── reports/                   ← Auto-generated after test run
│   ├── pom_test_report.html
│   └── framework.log
│
├── screenshots/               ← Populated on test failure
├── requirements.txt
└── pytest.ini                 ← pytest configuration
```

---

## Setup

### Prerequisites
- Python 3.8+
- Google Chrome installed

### Install Dependencies
```bash
pip install -r requirements.txt
```

---

## Running Tests

### Full suite
```bash
pytest
```

### With verbose output
```bash
pytest -v
```

### Specific test file
```bash
pytest tests/test_home_page.py -v
pytest tests/test_category_page.py -v
pytest tests/test_e2e_workflow.py -v
```

### Headed mode (see browser)
```bash
HEADLESS=false pytest -v
```

### Specific browser
```bash
BROWSER=firefox pytest -v
```

### Generate HTML report
```bash
pytest --html=reports/pom_test_report.html --self-contained-html
```

---

## Test Summary

| Test File | Tests | Coverage Area |
|---|---|---|
| test_home_page.py | 8 | Title, books grid, prices, ratings, pagination, sidebar |
| test_category_page.py | 10 | Heading, URL, breadcrumb, prices, ratings (Mystery/Science/Travel) |
| test_book_detail_page.py | 6 | Title, price, availability, rating, UPC, breadcrumb depth |
| test_e2e_workflow.py | 5 | Sidebar nav, drill-down, pagination, back-navigation |
| **Total** | **29** | |

---

## POM Architecture — How It Works

```
Test Code               Page Object             Selenium / Browser
─────────────           ───────────────         ──────────────────
home.click_category  →  cats = find_all(loc) →  driver.find_elements(By.CSS, "...")
   ("Mystery")          for cat in cats:         .click()
                            if cat.text == name:
                                cat.click()
```

Tests say WHAT, Page Objects say HOW, Selenium does the actual work.

---

## Industry Best Practices Applied

- **Page Object Model** — locators and actions per page class
- **Base Page inheritance** — no code duplication across pages
- **Explicit waits only** — zero `time.sleep()` calls in the entire codebase
- **Factory pattern** — `DriverFactory.get_driver()` for browser creation
- **Fixture scoping** — class-scoped driver reduces browser launches
- **Auto-screenshot on failure** — conftest hook captures PNG automatically
- **Centralised config** — all URLs and timeouts in `config/config.py`
- **Fluent return `self`** — page methods chain naturally
- **pytest markers** — smoke / regression / e2e tagging
- **HTML report** — `pytest-html` generates full run report

---

*Skills Quark Internship – Software Testing Track – Task 5*
