# brain.py - Lucky AI assistant ka dimaag (brain)
import datetime, json, os, threading, webbrowser
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()                      # .env file se GEMINI_API_KEY padhta hai
client = genai.Client()
MODEL = "gemini-flash-lite-latest"
MEMORY = "memory.json"

RULES = """You are Lucky, a friendly voice assistant made in Python.
Reply in Hinglish (Hindi words written in English letters).
Keep every reply short: 1-2 sentences.
Use the tools to open websites, tell the time, search and set reminders.
Old chat only has text, so for every new request call the tool again."""

# ---------- tasks: Lucky ke haath ----------
def open_website(url: str) -> str:
    """Open a website in the browser, e.g. youtube.com"""
    if not url.startswith("http"):
        url = "https://" + url
    webbrowser.open(url)
    return "opened " + url

def get_time() -> str:
    """Get the current date and time."""
    return datetime.datetime.now().strftime("%A, %d %B %Y, %I:%M %p")

def search_web(query: str) -> str:
    """Search Google for something."""
    webbrowser.open("https://www.google.com/search?q=" + query.replace(" ", "+"))
    return "searching " + query

def notify(message):               # reminder ka time hone par (app.py ise badalta hai)
    print("\n[Reminder]", message)

def set_reminder(minutes: float, message: str) -> str:
    """Remind the user about something after some minutes."""
    threading.Timer(minutes * 60, lambda: notify(message)).start()
    return f"reminder set for {minutes} minutes"

TOOLS = [open_website, get_time, search_web, set_reminder]

# ---------- memory: purani baatein file mein ----------
def load_memory():
    if not os.path.exists(MEMORY):
        return []
    with open(MEMORY, encoding="utf-8") as f:
        return json.load(f)

def save_memory():
    with open(MEMORY, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=1)

memory = load_memory()
history = [types.Content(role=m["role"], parts=[types.Part(text=m["text"])])
           for m in memory]

chat = client.chats.create(model=MODEL, history=history,
    config=types.GenerateContentConfig(system_instruction=RULES, tools=TOOLS))

def ask(text):
    reply = chat.send_message(text).text
    memory.append({"role": "user", "text": text})
    memory.append({"role": "model", "text": reply})
    save_memory()
    return reply

if __name__ == "__main__":
    while True:
        text = input("You: ")
        if text == "bye":
            break
        print("Lucky:", ask(text))
