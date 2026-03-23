from openai import OpenAI
import requests

client=OpenAI()

def get_weather(city):
    url=f"https://wttr.in/{city.lower()}?format=%C+%t"
    response=requests.get(url)

    if response.status_code==200:
        return f"The weather in {city} is {response.text}"
    return "Something is wrong"

def main():
    user_query=input("input ")
    response=client.chat.completions.create(
         model="gpt-4.1-mini",
    messages=[
        {
            "role": "user",
            "content": user_query
        }
    ])
    print(f"agent:{response.choices[0].message.content}")

main()