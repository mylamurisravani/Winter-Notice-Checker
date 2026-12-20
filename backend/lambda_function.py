Python 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import json
... import uuid
... from datetime import datetime, timezone
... import boto3
... 
... dynamodb = boto3.resource("dynamodb")
... table = dynamodb.Table("WinterNotices")
... 
... 
... def _response(status_code, body):
...     return {
...         "statusCode": status_code,
...         "headers": {
...             "Content-Type": "application/json",
...             "Access-Control-Allow-Origin": "*",
...             "Access-Control-Allow-Methods": "GET, POST, PUT, OPTIONS",
...             "Access-Control-Allow-Headers": "Content-Type",
...         },
...         "body": json.dumps(body),
...     }
... 
... 
... def _compute_status(valid_until_str):
...     try:
...         today = datetime.now(timezone.utc).date()
...         expiry = datetime.strptime(valid_until_str, "%Y-%m-%d").date()
...         return "ACTIVE" if expiry >= today else "OUTDATED"
...     except Exception:
...         return "UNKNOWN"
... 
... 
... def lambda_handler(event, context):
...     http = event.get("requestContext", {}).get("http", {})
...     method = http.get("method", "GET")
... 
...     if method == "OPTIONS":
...         return _response(200, {"ok": True})
... 
...     if method == "GET":
...         items = table.scan().get("Items", [])
...         for item in items:
...             item["status"] = _compute_status(item.get("valid_until", ""))
...         items.sort(key=lambda x: x.get("updated_at", ""), reverse=True)
...         return _response(200, {"notices": items})
... 
    if method in ("POST", "PUT"):
        body = json.loads(event.get("body") or "{}")
        notice_id = body.get("notice_id") or str(uuid.uuid4())[:8]
        item = {
            "notice_id": notice_id,
            "title": (body.get("title") or "Untitled Notice").strip(),
            "message": (body.get("message") or "").strip(),
            "valid_until": body.get("valid_until", "2026-12-20"),
            "updated_at": datetime.now(timezone.utc).isoformat(),
        }
        table.put_item(Item=item)
        item["status"] = _compute_status(item["valid_until"])
        return _response(201, {"notice": item})

