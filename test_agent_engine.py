import asyncio
from vertexai import agent_engines

async def main():
    # Placeholder for Agent Engine Resource ID
    # Note: Deployment failed due to IAM 'iam.serviceAccounts.getAccessToken' permissions on the project.
    # Replace this when the IAM issue is resolved and the agent is deployed!
    RESOURCE_ID = "projects/877385492942/locations/us-central1/reasoningEngines/1529401982538743808"
    
    if RESOURCE_ID == "YOUR_AGENT_ENGINE_RESOURCE_ID":
        print("Please replace YOUR_AGENT_ENGINE_RESOURCE_ID with the actual Resource ID.")
        return

    print(f"Connecting to Agent Engine: {RESOURCE_ID}")
    try:
        remote_app = agent_engines.get(RESOURCE_ID)
        remote_session = await remote_app.async_create_session(user_id="user_test")
        print("Session created:", remote_session)
        
        print("\nSending query...")
        async for event in remote_app.async_stream_query(
            user_id="user_test",
            session_id=remote_session["id"],
            message="Hey, say Hello World!",
        ):
            print(event)
    except Exception as e:
        print(f"Failed to connect or query: {e}")

if __name__ == "__main__":
    asyncio.run(main())
