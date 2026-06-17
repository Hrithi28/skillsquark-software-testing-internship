# REST API Testing Suite
## Skills Quark Internship | Software Testing Task 3

---

## Project Overview

A complete **Postman API test collection** targeting the public REST API at
`https://jsonplaceholder.typicode.com`, covering all 5 core HTTP methods
(GET, GET with query filter, POST, PUT, DELETE) with **48 automated test assertions**.

---

## Project Structure

```
api_testing/
├── README.md
├── collection/
│   └── SkillsQuark_API_Testing_Suite.postman_collection.json  ← Import this
├── reports/
│   └── API_Test_Report.html                                   ← Open in browser
└── docs/
    └── API_Test_Cases.md                                      ← Full TC documentation
```

---

## Endpoints Under Test

| EP ID  | Method | Endpoint            | Purpose                          |
|--------|--------|---------------------|----------------------------------|
| EP-001 | GET    | /users/1            | Fetch single user — schema check |
| EP-002 | GET    | /posts?userId=1     | Filtered list — 10 posts         |
| EP-003 | POST   | /posts              | Create new resource              |
| EP-004 | PUT    | /posts/1            | Full update of existing resource |
| EP-005 | DELETE | /posts/1            | Delete resource                  |

---

## How to Import & Run in Postman

### Step 1 — Import Collection
1. Open **Postman**
2. Click **Import** (top left)
3. Drag and drop `SkillsQuark_API_Testing_Suite.postman_collection.json`
4. Collection appears in the left sidebar

### Step 2 — Run via Collection Runner
1. Right-click the collection → **Run collection**
2. Settings: Iterations = 1, Delay = 200ms
3. Click **Run SkillsQuark – REST API Testing Suite**
4. Watch 48 tests execute live with pass/fail indicators

### Step 3 — Export Results
After running: **Export Results** → saves a JSON run summary you can attach to submission.

---

## How to Run via Newman (CLI)

Newman is Postman's command-line runner — useful for CI/CD pipelines.

```bash
# Install Newman
npm install -g newman
npm install -g newman-reporter-htmlextra

# Run collection
newman run collection/SkillsQuark_API_Testing_Suite.postman_collection.json \
  --reporters cli,htmlextra \
  --reporter-htmlextra-export reports/newman_report.html

# View report
open reports/newman_report.html
```

---

## Test Coverage Summary

| Category         | Tests | Description                                      |
|------------------|-------|--------------------------------------------------|
| Status Codes     | 10    | 200 OK, 201 Created — one per endpoint           |
| Response Time    | 10    | All responses < 2000–3000ms threshold            |
| Schema / Keys    | 10    | Required fields present in response body         |
| Data Types       | 6     | Numeric IDs, string titles, nested objects       |
| Business Logic   | 6     | Filter correctness, ID preservation, echo checks |
| Headers          | 4     | Content-Type: application/json                   |
| Negative Checks  | 2     | Not 404, not 5xx on DELETE                       |
| **Total**        | **48**| **48 assertions across 5 endpoints**             |

---

## Industry Best Practices Applied

- **Collection variables** — `baseUrl`, `userId`, `postId` centralised; no hardcoded URLs
- **Pre-request scripts** — dynamic body construction, logging
- **Test scripts** — assertions in Postman's `pm.test()` framework (Chai.js)
- **Chained tests** — `createdPostId` saved from POST and available to later requests
- **Descriptive test IDs** — `TC-001-01` format for traceability
- **Negative assertions** — verify absence of error codes, not just presence of 200
- **Response time thresholds** — performance baseline built into every test
- **Newman-compatible** — runs headless in CI/CD pipelines without UI

---

## Target API — JSONPlaceholder

| Attribute      | Value                                    |
|----------------|------------------------------------------|
| Base URL       | https://jsonplaceholder.typicode.com     |
| Type           | Free public fake REST API                |
| Auth Required  | No                                       |
| Rate Limiting  | None                                     |
| Resources      | /posts, /comments, /albums, /users, etc. |
| Ideal For      | API testing practice and automation demos|

---

*Prepared for Skills Quark Internship – Software Testing Track*
