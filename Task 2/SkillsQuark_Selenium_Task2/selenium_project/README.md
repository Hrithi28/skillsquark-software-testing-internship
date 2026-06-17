# Selenium Automation – Search & Filter Testing
## Skills Quark Internship | Software Testing Task 2

---

## Project Overview

Automated test suite written in **Python + Selenium WebDriver** that validates the
**search and filter functionality** of [books.toscrape.com](http://books.toscrape.com) —
a purpose-built live demo e-commerce site used widely in QA training.

### Why books.toscrape.com?
- Publicly available, stable, no login required
- Real paginated catalogue with category filters and search-like navigation
- Safe to automate (designed for scraping/testing practice)
- Mirrors real e-commerce search/filter patterns

---

## Project Structure

```
selenium_project/
├── README.md                  ← This file
├── requirements.txt           ← Python dependencies
├── config.py                  ← Central configuration
├── utils/
│   ├── driver_setup.py        ← WebDriver factory (Chrome headless)
│   └── logger.py              ← Logging utility
├── tests/
│   ├── test_search_filter.py  ← Main test suite (10 test cases)
│   └── test_runner.py         ← Run all tests + generate report
├── reports/
│   └── test_report.html       ← Auto-generated HTML report
└── screenshots/               ← Failure screenshots (auto-captured)
```

---

## Setup Instructions

### Prerequisites
- Python 3.8+
- Google Chrome installed
- Internet connection

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Run Tests
```bash
# Run full suite with report
python tests/test_runner.py

# Run with unittest directly
python -m pytest tests/test_search_filter.py -v
```

### View Report
Open `reports/test_report.html` in any browser.

---

## Test Cases Covered

| TC ID  | Category          | Description                                      | Priority |
|--------|-------------------|--------------------------------------------------|----------|
| TC-001 | Navigation        | Homepage loads successfully                      | Critical |
| TC-002 | Category Filter   | Filter by 'Mystery' category                     | High     |
| TC-003 | Category Filter   | Filter by 'Science' category                     | High     |
| TC-004 | Category Filter   | Filter by 'Travel' category                      | Medium   |
| TC-005 | Results Count     | Category page shows correct book count           | High     |
| TC-006 | Pagination        | Next page navigation works correctly             | High     |
| TC-007 | Book Detail       | Clicking a book opens detail page                | Critical |
| TC-008 | Price Filter      | Books in category have visible prices            | High     |
| TC-009 | Rating Filter     | Star ratings are displayed on results            | Medium   |
| TC-010 | Availability      | Stock status is shown on book pages              | Medium   |
| TC-011 | Breadcrumb Nav    | Breadcrumb reflects active category              | Low      |
| TC-012 | All Books View    | 'All' category shows 1000 books                  | High     |

---

## Technologies Used

| Tool              | Version   | Purpose                          |
|-------------------|-----------|----------------------------------|
| Python            | 3.8+      | Test scripting language          |
| Selenium WebDriver| 4.x       | Browser automation               |
| webdriver-manager | Latest    | Auto-manage ChromeDriver         |
| unittest          | Built-in  | Test framework                   |
| HtmlTestRunner    | Latest    | HTML report generation           |
| Chrome (headless) | Latest    | Browser under test               |

---

## Industry Best Practices Applied

- **Page Object Model (POM)** pattern for maintainability
- **Explicit waits** (WebDriverWait) — no `time.sleep()` calls
- **Screenshot on failure** — auto-captured to `/screenshots`
- **Centralised config** — URLs and timeouts in one place
- **Descriptive assertions** — clear failure messages
- **Headless execution** — CI/CD compatible
- **Teardown isolation** — each test cleans up after itself

---

*Prepared for Skills Quark Internship – Software Testing Track*
