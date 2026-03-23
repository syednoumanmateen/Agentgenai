from openai import OpenAI

client=OpenAI()

response=client.chat.completion.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role":"user",
            "content":[
                {"type":"text","text":"Generate a caption for this image in about 50 words"},
                {"type":"image_url","image_url":{"url":"https://images.pexels.com/photos/35606249/pexels-photo-35606249.jpeg?_gl=1*1u35f73*_ga*MjAxMTk1MzAzNy4xNzczNzg3MzQ2*_ga_8JE65Q40S6*czE3NzM3ODczNDYkbzEkZzAkdDE3NzM3ODczNDYkajYwJGwwJGgw"}}
            ]
        }
    ]
)

print(response.choices[0].message.content)