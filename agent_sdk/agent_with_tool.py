from agents import Agent, Runner, WebSearchTool
import requests

def get_weather(city):
    url=f"https://wttr.in/{city.lower()}?format=%C+%t"
    response=requests.get(url)

    if response.status_code==200:
        return f"The weather in {city} is {response.text}"
    return "Something is wrong"


hello_agent = Agent[any](
    name="Hello World Agent",
    instructions="You're an agent which greets the user and helps them ans using emojis and in funny way",
    tools=[
        WebSearchTool(),
        get_weather()
    ]
)

result = Runner.run_sync(hello_agent,"Hey there my name is Syed")

print(result.final_output)