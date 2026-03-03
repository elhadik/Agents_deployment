# Candescent ADK HelloWorld Agent

This repository contains a simple "hello world" Agent Development Kit (ADK) agent. The agent is configured to use Vertex AI and the `gemini-2.5-flash` model.

## Directory Structure

*   `my_agent/`: Contains the ADK agent source code.
    *   `agent.py`: The main agent definition (`root_agent`).
    *   `requirements.txt`: Python dependencies (`google-adk`, `google-cloud-aiplatform`, `fastapi`, `uvicorn`).
    *   `.env`: Environment variables configuration.
*   `test_agent_engine.py`: A Python client script to test the agent deployed on Google Cloud Vertex AI Agent Engine.
*   `curl_agent_engine.sh`: A Bash script with a `curl` command to test the agent deployed on Agent Engine.
*   `test_cloud_run.py`: A Python client script to test the agent deployed on Google Cloud Run.
*   `curl_cloud_run.sh`: A Bash script with a `curl` command to test the agent deployed on Cloud Run.

## Deployments

This agent has been configured for deployment to two different Google Cloud environments:

1.  **Google Cloud Run**: The agent is deployed as a containerized web service.
    *   Live URL: `https://adk-default-service-name-877385492942.us-central1.run.app`
2.  **Vertex AI Agent Engine**: The agent is deployed as a managed reasoning engine.
    *   Resource ID: `projects/877385492942/locations/us-central1/reasoningEngines/1529401982538743808`

## Testing

To test the deployments, you can use the provided client scripts. Ensure you have the Google Cloud CLI installed and have authenticated via `gcloud auth login` and `gcloud auth application-default login`.

### Testing Cloud Run

1.  Activate your Python virtual environment (if used during setup).
2.  Run the Python client:
    ```bash
    python test_cloud_run.py
    ```
3.  Or run the bash script:
    ```bash
    ./curl_cloud_run.sh
    ```

### Testing Agent Engine

1.  Activate your Python virtual environment.
2.  Run the Python client:
    ```bash
    python test_agent_engine.py
    ```
3.  Or run the bash script:
    ```bash
    ./curl_agent_engine.sh
    ```
