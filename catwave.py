import pyttsx3
import threading
from time import sleep
import os
import shutil
import random

# ---------------- TTS ----------------
engine = pyttsx3.init()
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[102].id)  # superstar
engine.setProperty("rate", 175)

# -------------- STATE ----------------
is_talking = False

# ---------------- CAT FRAMES ----------------
CAT_QUIET = [
r"          /\_/\          ",
r"         ( o   o )       ",
r"         |   ^   |       ",
r"          \_____/        ",
]

CAT_TALK = [
r"          /\_/\          ",
r"         ( o   o )       ",
r"         |   O   |       ",
r"          \_____/        ",
]

CAT_BLINK = [
r"          /\_/\          ",
r"         ( -   - )       ",
r"         |   ^   |       ",
r"          \_____/        ",
]

CAT_WARNING = [
r"          /\_/\          ",
r"         ( >   < )       ",
r"         |   O   |       ",
r"          \_____/        ",
]

# ---------------- UTILS ----------------
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def draw_centered(cat_lines):
    cols, rows = shutil.get_terminal_size()
    start_row = rows // 2 - len(cat_lines) // 2
    start_col = cols // 2 - len(cat_lines[0]) // 2
    print("\n" * max(0, start_row))
    for line in cat_lines:
        print(" " * start_col + line)

def estimate_speech_time(text, cps=13):
    return max(1.0, len(text) / cps)

def animate():
    while is_speaking:
        clear()
        draw_centered(CAT_TALK)
        sleep(2)
        clear()
        draw_centered(CAT_BLINK)
        sleep(0.25)
    clear()
    draw_centered(CAT_QUIET)

# ---------------- SPEAK FUNCTION ----------------
def speak_with_cat_wave(text, speed=0.1):
    global is_speaking
    # Run TTS in a separate thread
    def tts():
        engine.say(text)
        engine.runAndWait()
    speech_time = estimate_speech_time(text)
    t = threading.Thread(target=tts)
    t.start()
    t2= threading.Thread(target=animate)
    is_speaking = True
    t2.start()
    sleep(speech_time)
    is_speaking = False
    t.join()
    t2.join()

