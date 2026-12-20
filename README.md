# Is This Notice Still Valid?

A serverless campus and winter notice expiry checker built with **AWS Lambda (Function URL)**, **Amazon DynamoDB**, and a static **HTML/JS frontend**.

## Architecture & Data Contract

- **Frontend (`frontend/index.html`)**: Posts/updates notices, lists notices sorted by `updated_at`, renders `ACTIVE` / `OUTDATED` / `UNKNOWN` badges, and provides a **Set Expired** action (`valid_until: "2020-01-01"`).
- **Backend (`backend/lambda_function.py`)**: Handles `GET`, `POST`, `PUT`, and `OPTIONS` via Lambda Function URL with CORS headers, computes `status` in UTC against `valid_until` (`YYYY-MM-DD`), and persists items in DynamoDB.

### JSON Shape

```json
{
  "notice_id": "a1b2c3d4",
  "title": "Central Library Winter Timings",
  "message": "Open 9 AM - 6 PM during exams.",
  "valid_until": "2026-12-25",
  "updated_at": "2026-12-18T10:00:00+00:00",
  "status": "ACTIVE"
}
## Backend Verification
- **Service:** AWS Lambda (`WinterNoticesAPI`, Python 3.12) + DynamoDB (`WinterNotices`)
- **CORS Fix:** Managed solely by Lambda Function URL settings (removed duplicate headers from `_response()` in `lambda_function.py`)
- **Endpoint Check:** Verified `GET` returns `{"notices": []}` with `Auth: NONE` and a single `Access-Control-Allow-Origin: *` header
