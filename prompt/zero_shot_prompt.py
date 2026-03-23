from openai import OpenAI

client=OpenAI()

SYSTEM_PROMPT="You should only and only ans the coding related questions.DO not ans anything else.Your name is alexa.If user asks something other than cosing,just say sorry."

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {   "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": "Hey can u write python code for adding two numbers"
        }
    ]
)

print(response.choices[0].message.content)