import pyttsx3
import speech_recognition as sr
import eel
import time

print("Program started")

# ✅ INIT ENGINE ONLY ONCE
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 174)


def speak(text):
    try:
        eel.DisplayMessage(text)()
    except:
        pass

    engine.say(text)
    engine.runAndWait()


def takeCommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        eel.DisplayMessage("Listening...")()

        r.adjust_for_ambient_noise(source, duration=0.5)

        audio = r.listen(source, timeout=5, phrase_time_limit=6)

    try:
        print("Recognizing...")
        eel.DisplayMessage("Recognizing...")()

        query = r.recognize_google(audio, language="en-in")

        print("User said:", query)
        eel.DisplayMessage(query)()

        return query.lower()

    except Exception:
        print("Didn't understand")
        eel.DisplayMessage("Didn't understand")()
        speak("Say that again")
        return ""


@eel.expose
def allCommands(message=""):
    try:
        if message != "":
            query = message.lower()
            eel.DisplayMessage(query)()
        else:
            query = takeCommand()

        if query == "":
            eel.ShowHood()()
            return

        print("Final Query:", query)

        # ===== COMMAND LOGIC =====

        if "open" in query:
            from engine.feature import openCommand
            openCommand(query)

        elif "play" in query and "youtube" in query:
            from engine.feature import PlayYoutube
            PlayYoutube(query)

        elif "message" in query or "call" in query:
            from engine.feature import findContact, whatsApp

            contact_no, name = findContact(query)

            if contact_no != 0:
                if "message" in query:
                    speak("What message?")
                    msg = takeCommand()
                    whatsApp(contact_no, msg, 'message', name)

                elif "video" in query:
                    whatsApp(contact_no, "", 'video call', name)

                else:
                    whatsApp(contact_no, "", 'call', name)

        else:
            speak("I didn't understand that command")

    except Exception as e:
        print("ERROR:", e)
        speak("Something went wrong")

    eel.ShowHood()()