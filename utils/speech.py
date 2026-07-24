import asyncio
import edge_tts
import uuid
import os

OUTPUT_DIR = "outputs/audio"
os.makedirs(OUTPUT_DIR, exist_ok=True)


async def generate_voice(text, filepath):
    communicate = edge_tts.Communicate(
        text=text,
        voice="en-US-AriaNeural"
    )
    await communicate.save(filepath)


def text_to_speech(text):

    filename = f"{uuid.uuid4()}.mp3"

    filepath = os.path.join(OUTPUT_DIR, filename)

    asyncio.run(generate_voice(text[:1000], filepath))

    return filepath