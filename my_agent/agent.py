from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='helloworld_agent',
    description="A simple hello world agent.",
    instruction="You are a helpful assistant. Always respond with variations of 'Hello World!'.",
    tools=[],
)
