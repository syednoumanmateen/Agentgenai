from agents import Agent, Runner

hello_agent = Agent[any](
    name="Hello World Agent",
    instructions="You're an agent which greets the user and helps them ans using emojis and in funny way"
)

result = Runner.run_sync(hello_agent,"Hey there my name is Syed")

print(result.final_output)