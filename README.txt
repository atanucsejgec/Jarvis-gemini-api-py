Lucky – Python AI assistant (Lucky Tech video: "I Built a Python AI Assistant From Scratch")

Files
  brain.py   Gemini brain + memory (memory.json) + tasks (open sites, time, search, reminders)
  voice.py   listen (mic -> Gemini -> text) and speak (Edge neural voice)
  app.py     the window (customtkinter): type or press Speak

Setup
  1. Install Python 3 and VS Code.
  2. Get a free Gemini API key: aistudio.google.com -> Get API key -> Create API key
  3. Copy .env.example to .env and paste your key after GEMINI_API_KEY=
     (never share .env, never put the key in your code)
  4. In a terminal in this folder:
       python -m venv .venv
       .venv\Scripts\activate          (Windows)   or   source .venv/bin/activate   (Mac/Linux)
       pip install -r requirements.txt
  5. Run:  python brain.py   (text chat)   |   python voice.py   (voice test)   |   python app.py   (window)

Notes
  - Model: gemini-flash-lite-latest (fast). The free tier has a per-minute request limit; if you see a 429 error, wait a minute.
  - pygame-ce is a drop-in for pygame (import pygame). On Linux, tkinter may need: sudo apt install python3-tk
  - The voice uses Microsoft Edge's online TTS (edge-tts), so it needs internet.
