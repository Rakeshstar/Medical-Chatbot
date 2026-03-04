from gtts import gTTS
import uuid

def speak(text, lang):

    # Tanglish → Tamil voice
    if lang == "tanglish":
        language_code = "ta"
    elif lang == "tamil":
        language_code = "ta"
    else:
        language_code = "en"

    filename = f"static/{uuid.uuid4()}.mp3"

    tts = gTTS(text=text, lang=language_code)
    tts.save(filename)

    return filename