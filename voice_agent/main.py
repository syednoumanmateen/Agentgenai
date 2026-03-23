import asyncio
import speech_recognition as sr
from openai import OpenAI, AsyncOpenAI
from openai.helpers import LocalAudioPlayer

client = OpenAI()
async_client = AsyncOpenAI()

async def tts(speech: str):
    async with async_client.audio.speech.with_streaming_response.create(
        model="gpt-4o-mini-tts",
        voice="coral",
        instructions="Always speak in a cheerful manner, full of delight and happiness.",
        input=speech,
        response_format="pcm",
    ) as response:
        await LocalAudioPlayer().play(response)

def main():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        r.pause_threshold = 2

        SYSTEM_PROPMT="""
                You are an expert voice agent. You are given the transcript of what
                user has said usong voice
                You need to output as if you are an voice agent and whatever you speak
                will be converted into audio using AI and playback to user.
            """
        messages = [{"role":"system","content":SYSTEM_PROPMT}]

        while True:
            audio = r.listen(source)
            stt = r.recognize_google(audio)
            print("You said", stt)

            messages.append({"role":"user","content":stt})

            response=client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=messages
            )
            asyncio.run(tts(speech=response.choices[0].message.content))

main()