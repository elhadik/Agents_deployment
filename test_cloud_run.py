import requests
import json
import subprocess

APP_URL = "https://adk-default-service-name-877385492942.us-central1.run.app"
APP_NAME = "my_agent"
USER_ID = "user_cloud_ru_test"
SESSION_ID = "session_cloud_ru_test_01"

print(f"Testing App: {APP_URL}")

def get_token():
    try:
        return subprocess.check_output(["gcloud", "auth", "print-identity-token"]).strip().decode('utf-8')
    except:
        return ""

headers = {}
token = get_token()
if token:
    headers["Authorization"] = f"Bearer {token}"

# Create Session
session_url = f"{APP_URL}/apps/{APP_NAME}/users/{USER_ID}/sessions/{SESSION_ID}"
res = requests.post(session_url, json={}, headers=headers)
print(f"Create session status: {res.status_code}")
try:
    print(res.json())
except:
    print(res.text)

print("\n---")
# Query
query_url = f"{APP_URL}/run_sse"
payload = {
    "app_name": APP_NAME,
    "user_id": USER_ID,
    "session_id": SESSION_ID,
    "new_message": {
        "role": "user",
        "parts": [{"text": "Hello there!"}]
    },
    "streaming": False
}
print(f"Sending query to {query_url}...")
res = requests.post(query_url, json=payload, headers=headers)
print(f"Query status: {res.status_code}")
try:
    print(json.dumps(res.json(), indent=2))
except:
    print(res.text)
