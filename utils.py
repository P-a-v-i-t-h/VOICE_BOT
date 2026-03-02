import speech_recognition as sr

def takeCommand() -> str:
    """
    Listen on the default microphone and return the recognised
    speech as a lowercase string.  On failure return "None"
    so the caller can handle it the same way your existing code does.
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}")
    except sr.UnknownValueError:
        # speech was not clear enough
        return "None"
    except sr.RequestError:
        # network/Google API down
        return "None"

    return query.lower()