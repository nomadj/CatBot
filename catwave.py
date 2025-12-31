import pyttsx3
import threading
from time import sleep
import os
import shutil
import random
import soundfile as sf
import sounddevice as sd
import tempfile
from openai import OpenAI
from dotenv import load_dotenv
import subprocess

load_dotenv()

# ---------------- TTS ----------------
client = OpenAI(api_key=os.getenv("KEY"))
engine = pyttsx3.init()
voices = engine.getProperty("voices")
# for voice, i in enumerate(voices):
#     print(i, voice)
#     sleep(3)
engine.setProperty("voice", voices[29].id)  # superstar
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
        response = client.audio.speech.create(
            model="gpt-4o-mini-tts",
            voice="sage",
            input=text
            )
        ## voices ##
        ## alloy, ash, ballad, coral, echo, fable, nova, onyx,
        ## sage, shimmer, verse, marin, cedar
        
        # save to temp WAV
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
            for chunk in response.iter_bytes():
                f.write(chunk)
            # f.write(response.read())
            path = f.name
            
        # play
        # subprocess.run(["mpg123", "-q", path], check=True)
        
        ########### sounddevice wav format ###########
        data, sr = sf.read(path, dtype="float32")
        data *= 2.5
        sd.play(data, sr) ##########################
        sd.wait()###################################
        
        ##################################
        # engine.say(text) ### pyttsx3 ###
        # engine.runAndWait() ############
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

