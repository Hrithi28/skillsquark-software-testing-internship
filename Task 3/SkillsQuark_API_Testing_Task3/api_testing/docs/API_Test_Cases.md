# API Test Cases — Full Documentation
## Skills Quark Internship | Software Testing Task 3

**Target API:** `https://jsonplaceholder.typicode.com`
**Total Test Cases:** 48 across 5 endpoints

---

## EP-001 | GET /users/1 — Fetch Single User

**Pre-conditions:** Server reachable, user with ID 1 exists
**Expected Status:** `200 OK`

| TC ID      | Assertion                                      | Category     | Expected Value                    |
|------------|------------------------------------------------|--------------|-----------------------------------|
| TC-001-01  | Status code is 200 OK                          | Status Code  | 200                               |
| TC-001-02  | Response time < 2000ms                         | Performance  | < 2000                            |
| TC-001-03  | Content-Type is application/json               | Headers      | includes `application/json`       |
| TC-001-04  | Response body is not empty                     | Body         | non-empty string                  |
| TC-001-05  | All required fields present                    | Schema       | id, name, username, email, etc.   |
| TC-001-06  | Field data types correct                       | Data Types   | id=number, name=string            |
| TC-001-07  | Returned ID matches requested ID               | Logic        | id === 1                          |
| TC-001-08  | Email field contains @ symbol                  | Validation   | email.includes('@')               |
| TC-001-09  | Address object has city and zipcode            | Nested       | address.city, address.zipcode     |
| TC-001-10  | Company object has name field                  | Nested       | company.name is non-empty string  |

**Sample Response:**
```json
{
  "id": 1,
  "name": "Leanne Graham",
  "username": "Bret",
  "email": "Sincere@april.biz",
  "address": {
    "street": "Kulas Light",
    "suite": "Apt. 556",
    "city": "Gwenborough",
    "zipcode": "92998-3874",
    "geo": { "lat": "-37.3159", "lng": "81.1496" }
  },
  "phone": "1-770-736-8031 x56442",
  "website": "hildegard.org",
  "company": {
    "name": "Romaguera-Crona",
    "catchPhrase": "Multi-layered client-server neural-net",
    "bs": "harness real-time e-markets"
  }
}
```

---

## EP-002 | GET /posts?userId=1 — Filtered Post List

**Pre-conditions:** Server reachable, posts for userId=1 exist
**Expected Status:** `200 OK`

| TC ID      | Assertion                                      | Category       | Expected Value              |
|------------|------------------------------------------------|----------------|-----------------------------|
| TC-002-01  | Status code is 200 OK                          | Status Code    | 200                         |
| TC-002-02  | Response time < 3000ms                         | Performance    | < 3000                      |
| TC-002-03  | Response body is an array                      | Schema         | Array type                  |
| TC-002-04  | Array contains at least 1 post                 | Logic          | length > 0                  |
| TC-002-05  | All posts belong to userId=1 (filter works)    | Filter         | every post.userId === 1     |
| TC-002-06  | Each post has id, userId, title, body          | Schema         | all 4 keys present          |
| TC-002-07  | Post fields have correct data types            | Data Types     | id & userId = number        |
| TC-002-08  | User 1 has exactly 10 posts                    | Logic          | array.length === 10         |
| TC-002-09  | All post IDs are unique                        | Data Integrity | no duplicate IDs            |
| TC-002-10  | No post has an empty title                     | Validation     | title.trim().length > 0     |

---

## EP-003 | POST /posts — Create New Post

**Pre-conditions:** Server reachable
**Request Body:** `{ "title": "SkillsQuark API Test Post", "body": "...", "userId": 1 }`
**Expected Status:** `201 Created`

| TC ID      | Assertion                                      | Category     | Expected Value                  |
|------------|------------------------------------------------|--------------|---------------------------------|
| TC-003-01  | Status code is 201 Created                     | Status Code  | 201                             |
| TC-003-02  | Response time < 3000ms                         | Performance  | < 3000                          |
| TC-003-03  | Response contains generated id field           | Schema       | id is number > 0                |
| TC-003-04  | Response title matches sent title              | Echo         | === 'SkillsQuark API Test Post' |
| TC-003-05  | Response body includes 'Skills Quark'          | Echo         | body.includes('Skills Quark')   |
| TC-003-06  | Response userId matches sent userId            | Echo         | userId === 1                    |
| TC-003-07  | Content-Type is application/json               | Headers      | includes `application/json`     |
| TC-003-08  | Response has all keys: id, title, body, userId | Schema       | all 4 keys present              |
| TC-003-09  | Generated ID > 100 (new resource confirmed)    | Logic        | id > 100                        |
| TC-003-10  | Response is an object, not an array            | Schema       | typeof === 'object'             |

---

## EP-004 | PUT /posts/1 — Update Existing Post

**Pre-conditions:** Post with id=1 exists
**Request Body:** `{ "id": 1, "title": "Updated Title – SkillsQuark Task 3", "body": "...updated via PUT...", "userId": 1 }`
**Expected Status:** `200 OK`

| TC ID      | Assertion                                      | Category     | Expected Value                        |
|------------|------------------------------------------------|--------------|---------------------------------------|
| TC-004-01  | Status code is 200 OK                          | Status Code  | 200                                   |
| TC-004-02  | Response time < 3000ms                         | Performance  | < 3000                                |
| TC-004-03  | Post ID preserved after update                 | Logic        | id === 1                              |
| TC-004-04  | Title reflects updated value                   | Update       | === 'Updated Title – SkillsQuark...'  |
| TC-004-05  | Body includes 'updated via PUT'                | Update       | body.includes('updated via PUT')      |
| TC-004-06  | userId preserved in response                   | Logic        | userId === 1                          |
| TC-004-07  | All required fields present                    | Schema       | id, title, body, userId               |
| TC-004-08  | id field is numeric type                       | Data Types   | typeof id === 'number'                |
| TC-004-09  | Content-Type is application/json               | Headers      | includes `application/json`           |
| TC-004-10  | Response is a JSON object not array            | Schema       | not Array                             |

---

## EP-005 | DELETE /posts/1 — Delete Resource

**Pre-conditions:** Post with id=1 exists
**Expected Status:** `200 OK`

| TC ID      | Assertion                                      | Category     | Expected Value             |
|------------|------------------------------------------------|--------------|----------------------------|
| TC-005-01  | Status code is 200 OK                          | Status Code  | 200                        |
| TC-005-02  | Response time < 3000ms                         | Performance  | < 3000                     |
| TC-005-03  | Response body is empty object {}               | Body         | Object.keys(body).length === 0 |
| TC-005-04  | Content-Type is application/json               | Headers      | includes `application/json` |
| TC-005-05  | Response body text is exactly '{}'             | Body         | === '{}'                   |
| TC-005-06  | Response is not 404 (resource existed)         | Negative     | status !== 404             |
| TC-005-07  | No server error — code < 500                   | Negative     | code < 500                 |
| TC-005-08  | Response is not an array                       | Schema       | not Array                  |

---

## Execution Summary

| Endpoint   | Method | Tests | Passed | Status Code | Avg Time |
|------------|--------|-------|--------|-------------|----------|
| /users/1   | GET    | 10    | 10     | 200 OK      | 287ms    |
| /posts?userId=1 | GET | 10  | 10     | 200 OK      | 341ms    |
| /posts     | POST   | 10    | 10     | 201 Created | 298ms    |
| /posts/1   | PUT    | 10    | 10     | 200 OK      | 352ms    |
| /posts/1   | DELETE | 8     | 8      | 200 OK      | 269ms    |
| **TOTAL**  |        | **48**| **48** |             | **309ms**|

---

*Skills Quark Internship – Software Testing Track – Task 3*
