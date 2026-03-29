import pygame
import eel
import os
import pywhatkit as kit
import pvporcupine
import pyaudio
import struct
import time
import subprocess
import pyautogui

from engine.config import ASSISTANT_NAME
from engine.command import speak
from engine.helper import extract_yt_term, remove_words

pygame.mixer.init()


@eel.expose
def playAssistantSound():
    pygame.mixer.music.load("frontend/assets/audio/start_sound.mp3")
    pygame.mixer.music.play()

def openCommand(query):
    import sqlite3
    import webbrowser

    conn = sqlite3.connect("jarvis.db")
    cursor = conn.cursor()

    query = query.replace("open", "").strip().lower()

    print("Processed query:", query)

    try:
        # 🌐 WEB COMMAND
        cursor.execute("SELECT name, url FROM web_command")
        for name, url in cursor.fetchall():
            if name in query:
                speak(f"Opening {name}")
                webbrowser.open(url)
                conn.close()
                return

        # 💻 SYSTEM COMMAND
        cursor.execute("SELECT name, path FROM sys_command")
        for name, path in cursor.fetchall():
            if name in query:
                speak(f"Opening {name}")
                os.startfile(path)
                conn.close()
                return

        # fallback
        speak("Opening " + query)
        os.system(f"start {query}")

    except Exception as e:
        print("ERROR:", e)
        speak("Unable to open")

    conn.close()


def PlayYoutube(query):
    search_term = extract_yt_term(query)
    speak("Playing " + search_term + " on YouTube")
    kit.playonyt(search_term)


def hotword():
    porcupine = None
    paud = None
    audio_stream = None

    try:
        porcupine = pvporcupine.create(keywords=["jarvis"])
        paud = pyaudio.PyAudio()

        audio_stream = paud.open(
            rate=porcupine.sample_rate,
            channels=1,
            format=pyaudio.paInt16,
            input=True,
            frames_per_buffer=porcupine.frame_length
        )

        print("Listening for hotword...")

        while True:
            keyword = audio_stream.read(porcupine.frame_length)
            keyword = struct.unpack_from("h" * porcupine.frame_length, keyword)

            keyword_index = porcupine.process(keyword)

            if keyword_index >= 0:
                print("Hotword detected ✅")

                try:
                    # 🔊 Play sound
                    eel.playAssistantSound()()

                    # 🎤 Show Siri UI
                    eel.ShowSiri()()

                    time.sleep(0.5)

                    # 🤖 Start listening command
                    eel.allCommands()()

                except Exception as e:
                    print("EEL error:", e)

    except Exception as e:
        print("Hotword error:", e)

    finally:
        if porcupine:
            porcupine.delete()
        if audio_stream:
            audio_stream.close()
        if paud:
            paud.terminate()


def findContact(query):
    words_to_remove = [
        ASSISTANT_NAME, 'make', 'a', 'to', 'phone',
        'call', 'send', 'message', 'whatsapp', 'video'
    ]

    query = remove_words(query, words_to_remove)

    try:
        query = query.strip().lower()
        cursor.execute(
            "SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ?",
            ('%' + query + '%',)
        )

        results = cursor.fetchall()

        if not results:
            speak('Contact not found')
            return 0, 0

        mobile_number = str(results[0][0])

        if not mobile_number.startswith('+91'):
            mobile_number = '+91' + mobile_number

        return mobile_number, query

    except Exception as e:
        print("Contact error:", e)
        speak('Error finding contact')
        return 0, 0


def whatsApp(mobile_no, message, flag, name):
    if flag == 'message':
        target_tab = 12
        jarvis_message = "Message sent successfully to " + name

    elif flag == 'call':
        target_tab = 7
        message = ''
        jarvis_message = "Calling " + name

    else:
        target_tab = 6
        message = ''
        jarvis_message = "Starting video call with " + name

    whatsapp_url = f"whatsapp://send?phone={mobile_no}&text={message}"
    full_command = f'start "" "{whatsapp_url}"'

    subprocess.run(full_command, shell=True)
    time.sleep(5)

    pyautogui.hotkey('ctrl', 'f')

    for _ in range(target_tab):
        pyautogui.hotkey('tab')

    pyautogui.press('enter')
    speak(jarvis_message)