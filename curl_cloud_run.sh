#!/bin/bash

export APP_URL="https://adk-default-service-name-877385492942.us-central1.run.app"
export APP_NAME="my_agent"
export USER_ID="u_curl_test"
export SESSION_ID="sess_curl_test_01"
TOKEN=$(gcloud auth print-identity-token)

echo "Creating session..."
curl -s -X POST \
  "$APP_URL/apps/$APP_NAME/users/$USER_ID/sessions/$SESSION_ID" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{}'
echo ""
echo "---"

echo "Sending query..."
curl -s -X POST \
  "$APP_URL/run_sse" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "app_name": "'$APP_NAME'",
    "user_id": "'$USER_ID'",
    "session_id": "'$SESSION_ID'",
    "new_message": {
        "role": "user",
        "parts": [{"text": "Hi! Say Hello World!"}]
    },
    "streaming": false
}'
echo ""
