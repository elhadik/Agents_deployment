#!/bin/bash
PROJECT_ID="elhadik-sandbox-2"
LOCATION_ID="us-central1"
# Placeholder for Agent Engine Resource ID
# Note: Deployment failed due to IAM permissions. Replace once deployed!
RESOURCE_ID="projects/877385492942/locations/us-central1/reasoningEngines/1529401982538743808"

if [ "$RESOURCE_ID" = "YOUR_AGENT_ENGINE_RESOURCE_ID" ]; then
    echo "Please replace YOUR_AGENT_ENGINE_RESOURCE_ID with the actual Resource ID."
    exit 1
fi

echo "Creating session..."
SESSION_RES=$(curl -s \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://$LOCATION_ID-aiplatform.googleapis.com/v1/$RESOURCE_ID:query" \
  -d '{"class_method": "async_create_session", "input": {"user_id": "u_test"}}')

echo "Session response: $SESSION_RES"

SESSION_ID=$(echo $SESSION_RES | grep -o '"id": "[^"]*' | cut -d'"' -f4)

if [ -z "$SESSION_ID" ]; then
    echo "Could not extract session ID. The response might be an error."
    exit 1
fi

echo "Sending query with session: $SESSION_ID"
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://$LOCATION_ID-aiplatform.googleapis.com/v1/$RESOURCE_ID:streamQuery?alt=sse" \
  -d '{
    "class_method": "async_stream_query",
    "input": {
        "user_id": "u_test",
        "session_id": "'$SESSION_ID'",
        "message": "Hi, say Hello World!"
    }
}'
echo ""
