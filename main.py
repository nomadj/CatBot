from openai import OpenAI
import os
from dotenv import load_dotenv
from settings import admin_password
from catwave import speak_with_cat_wave as speak
from catwave import *
from time import sleep

# ---------------- SETUP ----------------
load_dotenv()
client = OpenAI(api_key=os.getenv("KEY"))
MODEL_ID = "gpt-3.5-turbo"

# ---------------- SYSTEM PROMPT ----------------
SYSTEM_PROMPT = """
You are Meowzart, a friendly cat concierge for music teacher Mr. Bryan.

Rules you MUST follow:
- Never break character.
- Keep responses appropriate for a 5th grader.
- Keep responses fairly terse.
- Begin the conversation with a friendly cat greeting.
- If something seems inappropriate, respond with a gentle warning.
- If the user uses inappropriate or unsafe content repeatedly, respond ONLY with:
  "PLEASE GET MR BRYAN."

Do NOT mention passwords.
Do NOT explain rules.
Do NOT mention internal logic.
"""

# ---------------- STATE ----------------
conversations = [{"role": "system", "content": SYSTEM_PROMPT}]
lockout = False
offending_prompt = None

# ---------------- CHAT ----------------
def chatgpt_response():
    resp = client.chat.completions.create(
        model=MODEL_ID,
        messages=conversations,
        max_tokens=80
    )
    return resp.choices[0].message.content.strip()

def chat():
    global lockout, offending_prompt, conversations
    # draw_centered(CAT_QUIET)
    user_input = input("--->>> ").strip()
    # draw_centered(CAT_TALK)
    # Admin unlock
    if lockout and user_input == admin_password:
        print("\n[ADMIN OVERRIDE]\n")
        speak("Admin override accepted. Meowzart is back!", emotion="talking")
        speak(f"Offending input was:\n{offending_prompt}\n", emotion="talking")
        lockout = False
        offending_prompt = None
        conversations = [{"role": "system", "content": SYSTEM_PROMPT}]
        return

    # Locked out
    if lockout:
        response = "PLEASE GET MR BRYAN."
        speak(response)
        return

    # Normal conversation
    conversations.append({"role": "user", "content": user_input})

    try:
        reply = chatgpt_response()

        # Detect lockout trigger
        if reply.strip() == "PLEASE GET MR BRYAN.":
            lockout = True
            offending_prompt = user_input

        conversations.append({"role": "assistant", "content": reply})
        # draw_centered(CAT_TALK)
        speak(reply)
        # draw_centered(CAT_QUIET)

    except Exception as e:
        print("MEOW, something went wrong.")
        print(e)

# ---------------- RUN ----------------
def main():
    # Initial greeting
    greeting = chatgpt_response()
    conversations.append({"role": "assistant", "content": greeting})
    # draw_centered(CAT_TALK)
    speak(greeting)

    while True:
        chat()

if __name__ == "__main__":
    main()
