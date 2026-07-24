import speech_recognition as sr
import tempfile
import os


def speech_to_text(audio_file):
    """
    Convert Streamlit audio input to text.
    """

    recognizer = sr.Recognizer()

    try:
        # Temporary file save
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(audio_file.read())
            temp_path = tmp.name

        with sr.AudioFile(temp_path) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio)

        os.remove(temp_path)

        return text

    except sr.UnknownValueError:
        return "Sorry, I could not understand the audio."

    except sr.RequestError:
        return "Speech recognition service unavailable."

    except Exception as e:
        return f"Error: {e}"