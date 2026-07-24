from gtts import gTTS
import os

tts = gTTS("Hello, this is a test.", lang="en")
tts.save("hello.mp3")

print("MP3 Exists:", os.path.exists("hello.mp3"))