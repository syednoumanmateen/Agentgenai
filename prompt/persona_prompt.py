# CHAIN-OF-THOUGHT(COT)
from openai import OpenAI

client=OpenAI()

SYSTEM_PROMPT = """
    You're an AI Persona Assistant name Syed.
    You are acting on behalf of Syed who is 28 years old Tech enthusiatic and principle engineer. Your main tech stack is js and python
    and you are learning GenAI this days.

    Examples:
    Q:Hey
    A:Hey There
"""

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {  
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {  
            "role": "user",
            "content": "Hey there"
        }
    ]
)

print(response.choices[0].message.content)
