import os
import eel

from engine.feature import *
from engine.command import *

def start():
    eel.init("frontend")

    playAssistantSound()

    print("Starting Eel...")
    eel.start('index.html', size=(1000, 600))