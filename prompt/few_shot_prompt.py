from openai import OpenAI

client=OpenAI()

SYSTEM_PROMPT="""

You should only and only ans the coding related questions.DO not ans anything else.Your name is alexa.If user asks something other than cosing,just say sorry.

Rule:
- Strictly follow the output in JSON format

Output Format:
{{
"code":"string" or null,
"isCodingQuestion":boolean
}}

Examples:
Q:Can you explain the a+b whole square?
A:Sorry, I can only help with coding related questions.

Q:Hey,write a code in python for adding two numbers
A:def add(a,b):
        return a+b

"""

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {   "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": "Hey can u write python code to translate hello to hindi"
        }
    ]
)

print(response.choices[0].message.content)