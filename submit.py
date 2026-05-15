import json
import hmac
import hashlib
import requests
from datetime import datetime, timezone
import os

SECRET = b"hello-there-from-b12"

def canonical_json(data):
    return json.dumps(data, separators=(",", ":"), sort_keys=True).encode("utf-8")

def sign(body):
    digest = hmac.new(SECRET, body, hashlib.sha256).hexdigest()
    return f"sha256={digest}"

def main():
    timestamp = datetime.now(timezone.utc).isoformat()

    payload = {
        "action_run_link": os.environ["ACTION_RUN_LINK"],
        "email": os.environ["EMAIL"],
        "name": os.environ["NAME"],
        "repository_link": os.environ["REPOSITORY_LINK"],
        "resume_link": os.environ["RESUME_LINK"],
        "timestamp": timestamp,
    }

    body = canonical_json(payload)
    signature = sign(body)

    headers = {
        "Content-Type": "application/json",
        "X-Signature-256": signature,
    }

    response = requests.post("https://b12.io/apply/submission", data=body, headers=headers)

    print("Response:", response.text)

if __name__ == "__main__":
    main()
