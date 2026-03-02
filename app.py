from email.mime import audio
from pydoc import text
from utils import takeCommand
import PIL
from anyio import current_time
import pyttsx3
import datetime
from speech_recognition import Recognizer, Microphone
import speech_recognition as sr
import wikipedia
import webbrowser as wb
import os
import random
import pyautogui
import pyjokes 
import pyaudio
import smtplib

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 150)
engine.setProperty('volume', 1)


def speak(audio) -> None:
    engine.say(audio)
    engine.runAndWait()


def time() -> None:
    """Tells the current time."""
    speak(audio=f"The current time is {datetime.datetime.now().strftime('%I:%M:%S %p')}")
    current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
    speak(f"The current time is {current_time}")
    print("The current time is", current_time)


def date() -> None:
    """Tells the current date."""
    now = datetime.datetime.now()
    speak("The current date is")
    speak(f"{now.day} {now.strftime('%B')} {now.year}")
    print(f"The current date is {now.day}/{now.month}/{now.year}")


def wishme() -> None:
    """Greets the user based on the time of day."""
    speak("hello sir Iam jarvis how can I assist you?")
    print("Welcome back, sir!")

    hour = datetime.datetime.now().hour
    if 4 <= hour < 12:
        speak("Good morning!")
        print("Good morning!")
    elif 12 <= hour < 16:
        speak("Good afternoon!")
        print("Good afternoon!")
    elif 16 <= hour < 24:
        speak("Good evening!")
        print("Good evening!")
    else:
        speak("Good night, see you tomorrow.")

    assistant_jarvis = load_name()
    speak(f"{assistant_jarvis} at your service. Please tell me how may I assist you.")
    print(f"{assistant_jarvis} at your service. Please tell me how may I assist you.")


def screenshot() -> None:
    """Takes a screenshot and saves it."""
    img = pyautogui.screenshot()
    img_path = os.path.expanduser("~\\Pictures\\screenshot.png")
    # img.save(img_path)='C:\\Users\\HP\\Pictures\\screenshot.png'
    speak(f"Screenshot saved as {img_path}")
    print(f"Screenshot saved as {img_path}.")

def takecommand() -> str | None:
    """Takes microphone input from the user and returns it as text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1

        try:
            audio = r.listen(source, timeout=5)  # Listen with a timeout
        except sr.WaitTimeoutError:
            speak("Timeout occurred. Please try again.")
            return None

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}")
        return query.lower()
    except sr.UnknownValueError:
            speak("Sorry, I did not understand that.")
            print("Sorry, I did not understand that.")
    except sr.RequestError:
            speak("Speech recognition service is unavailable.")
            return None
    except Exception as e:
            speak(f"An error occurred: {e}")
            print(f"Error: {e}")

def play_music(song_name=None) -> None:
    """Plays music from the user's Music directory."""
    song_dir = os.path.expanduser("~\\Music")
    songs = os.listdir(song_dir)

    if song_name:
        songs = [song for song in songs if song_name.lower() in song.lower()]

    if songs:
        song = random.choice(songs)
        os.startfile(os.path.join(song_dir, song))
        speak(f"Playing {song}.")
        print(f"Playing {song}.")
    else:
        speak("No song found.")
        print("No song found.")

def set_name() -> None:
    """Sets a new name for the assistant."""
    speak("What would you like to name me?")
    name = takecommand()
    if name:
        with open("assistant_name.txt", "w") as file:
            file.write(name)
        speak(f"Alright, I will be called {name} from now on.")
    else:
        speak("Sorry, I couldn't catch that.")

def load_name() -> str:
    """Loads the assistant's name from a file, or uses a default name."""
    try:
        with open("assistant_name.txt", "r") as file:
            return file.read().strip()
    except FileNotFoundError:
        return "Jarvis"  # Default name


def search_wikipedia(query):
    """Searches Wikipedia and returns a summary."""
    try:
        speak("Searching Wikipedia...")
        result = wikipedia.summary(query, sentences=2)
        speak(result)
        print(result)
    except wikipedia.exceptions.DisambiguationError:
        speak("Multiple results found. Please be more specific.")
    except Exception:
        speak("I couldn't find anything on Wikipedia.")

def sendEmail(to, content):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        # Replace with your email and app password (enable less secure apps or use App Passwords)
        server.login('rpavithrpavith6@gmail.com', '1138')
        server.sendmail('rpavithrpavith6@gmail.com', to, content)
        server.close()
        print("Email sent successfully.")
    except Exception as e:
        print(f"Failed to send email: {e}")




if __name__ == "__main__":
    wishme()

    while True:
        query = takecommand()
        if not query:
            continue

        if "time" in query:
            time()
            
        elif "date" in query:
            date()

        elif "wikipedia" in query:
            query = query.replace("wikipedia", "").strip()
            search_wikipedia(query)

        elif "play music" in query:
            song_name = query.replace("play music", "").strip()
            play_music(song_name)

        elif "open youtube" in query:
            wb.open("youtube.com")
            
        elif "open google" in query:
            wb.open("google.com")

        elif"open linkedin" in query:
            wb.open("https://www.linkedin.com/in/pavith-r/")
        
        elif "open github" in query:
            wb.open("https://github.com/P-a-v-i-t-h")
        
        elif"open desktop"in query:
            desktop_path = os.path.expanduser("C:\\Users\\ELCOT\\OneDrive\\Desktop")
            os.startfile(desktop_path)
        elif "open vs code" in query:
            code_path = "C:\\Users\\ELCOT\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(code_path)

        elif "open command prompt" in query:
            os.system("start cmd")
        
        elif "open notepad" in query:
            os.system("start notepad")

        elif "open calculator" in query:
            os.system("start calc") 

        elif "open camera" in query:
            os.system("start microsoft.windows.camera:")

        elif "open control panel" in query:
            os.system("start control")

        elif "open task manager" in query: 
            os.system( "start taskmgr")

        elif "change your name" in query:
            set_name()

        elif "screenshot" in query:
            screenshot()
            speak("I've taken screenshot, please check it")

        elif "tell me a joke" in query:
            joke = pyjokes.get_joke()
            speak(joke)
            print(joke)

        elif "shutdown" in query:
            speak("Shutting down the system, goodbye!")
            os.system("shutdown /s /f /t 1")
            break
            
        elif "restart" in query:
            speak("Restarting the system, please wait!")
            os.system("shutdown /r /f /t 1")
            break
            
        elif "offline" in query or "exit" in query:
            speak("Going offline. Have a good day!")
            break

        elif 'email to me' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                if content != "None":
                    to = "rpavithrpavith6@gmail.com"  # Replace with actual email
                    sendEmail(to, content)
                    speak("Email has been sent!")
                else:
                    speak("No message content provided.")
            except Exception as e:
                print(e)
                speak("Sorry, I am not able to send this email at the moment.")