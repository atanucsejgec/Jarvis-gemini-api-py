# Lucky: my own JARVIS-style AI assistant in Python

From the Lucky Tech video **"I Built My Own JARVIS in Python"**. It listens, talks back, remembers your chats, and gets things done (opens websites, tells the time, sets reminders), all with free tools.

| File | What it does |
|---|---|
| `brain.py` | Gemini brain + memory (`memory.json`) + tasks (open sites, time, search, reminders) using function calling |
| `voice.py` | Listen (mic → Gemini → text) and speak (Edge neural voice) |
| `app.py` | The window app (customtkinter): type or press **Speak** |

## Setup
1. Install Python 3.10+ and VS Code.
2. Get a free Gemini API key: [aistudio.google.com](https://aistudio.google.com) → Get API key → Create API key.
3. Copy `.env.example` to `.env` and paste your key after `GEMINI_API_KEY=`.
   Never share `.env` and never put the key in your code (`.gitignore` keeps it out of Git).
4. In a terminal in this folder:
   ```
   python -m venv .venv
   .venv\Scripts\activate            # Windows
   source .venv/bin/activate         # Mac/Linux
   pip install -r requirements.txt
   ```
5. Run: `python brain.py` (text chat), `python voice.py` (voice test) or `python app.py` (the window).

## Notes
- Model: `gemini-flash-lite-latest` (fast). The free tier has a per-minute limit; if you see a 429 error, wait a minute.
- `pygame-ce` is a drop-in for pygame (`import pygame`). On Linux, tkinter may need `sudo apt install python3-tk`.
- The voice uses Microsoft Edge's online TTS (`edge-tts`), so it needs internet.

Inspired by JARVIS from Marvel's Iron Man; a fan project, not affiliated with Marvel or Disney.
