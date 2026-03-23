from agents import Agent, Runner

spanish_agent = Agent[any](
    name="Spanish Agent",
    instructions="You translate user message to Spanish",
)

french_agent = Agent[any](
    name="French Agent",
    instructions="You translate user message to French",
)

orchestrator_agent = Agent[any](
    name="orchestrator_agent",
    instructions=(
        "You are a translation agent. You use the tools given to you to translate."
        "If asked for multiple translations, you call the relevant tools."
    ),
    tools=[
        spanish_agent.as_tool(
            tool_name="translate_to_spanish",
            tool_description="Translate user message to Spanish"
        ),
        french_agent.as_tool(
            tool_name="translate_to_french",
            tool_description="Translate user message to French"
        )
    ]
)

result = Runner.run(orchestrator_agent, input="Say, hello how are you? in Spanish.")
print(result.final_output)

result2 = Runner.run(orchestrator_agent, input="Say, hello how are you? in French.")
print(result2.final_output)