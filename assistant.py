import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import webbrowser
import sys
import time
import os   # for clean exit

# Initialize TTS engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # female voice
engine.setProperty('rate', 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.5)  # pause for audibility

def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙 Listening...")
        listener.pause_threshold = 1
        audio = listener.listen(source)
    try:
        print("Recognizing...")
        command = listener.recognize_google(audio, language="en-in")
        print(f"You said: {command}\n")
    except Exception:
        speak("Sorry, I didn't catch that. Please say again.")
        return "None"
    return command.lower()

def wish_me():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("I am your voice assistant. How can I help you?")
    time.sleep(0.5)

def run_assistant():
    print("🚀 Voice Assistant Started")
    wish_me()
    while True:
        command = take_command()

        # Wikipedia search
        if "wikipedia" in command:
            query = command.replace("wikipedia", "").strip()
            if query:
                speak(f"Searching Wikipedia for {query}")
                print(f"🔎 Searching Wikipedia for {query}...")
                try:
                    results = wikipedia.summary(query, sentences=2)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.DisambiguationError as e:
                    option = e.options[0]  # pick first option if too broad
                    speak(f"Your query is too broad. Did you mean {option}?")
                except wikipedia.exceptions.PageError:
                    speak("Sorry, I could not find any page about that.")
                except Exception as e:
                    speak("Something went wrong while searching Wikipedia.")
                    print("Error:", e)
            else:
                speak("Please tell me what to search on Wikipedia.")

        # Local time
        elif "time" in command:
            local_time = datetime.datetime.now().strftime("%I:%M %p")
            print(f"🕒 Current local time: {local_time}")
            speak(f"The time is {local_time}")

        # YouTube search/play
        elif "youtube" in command:
            query = command.replace("youtube", "").strip()
            if query:
                speak(f"Searching YouTube for {query}")
                print(f"🎬 Opening YouTube for {query}")
                pywhatkit.playonyt(query)
            else:
                webbrowser.open("https://youtube.com")
                speak("Opening YouTube")

        # Play music via YouTube
        elif "play" in command:
            song = command.replace("play", "").strip()
            speak(f"Playing {song}")
            pywhatkit.playonyt(song)

        # Open Google
        elif "open google" in command:
            webbrowser.open("https://google.com")
            speak("Opening Google")

        # Stop/Exit assistant
        elif "stop" in command or "exit" in command or "quit" in command:
            speak("Goodbye! Have a nice day.")
            print("🛑 Voice Assistant Stopped")
            os._exit(0)   # clean exit

        else:
            speak("Sorry, I cannot do that yet. Please try something else.")

if __name__ == "__main__":
    try:
        run_assistant()
    except Exception:
        os._exit(0)  # fallback clean exit
