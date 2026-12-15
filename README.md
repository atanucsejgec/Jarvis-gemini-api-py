<p align="center">
  <img src="docs/hero.svg" alt="Lucky, a Python voice assistant: you press Speak, the mic records 5 seconds, Gemini turns it into text, calls open_website and the browser opens youtube.com, Lucky answers in Hinglish with an Edge neural voice, then a typed request sets a reminder that fires 5 minutes later" width="100%">
</p>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-flash--lite-8AB4F8?style=for-the-badge&logo=googlegemini&logoColor=white)
![customtkinter](https://img.shields.io/badge/UI-customtkinter-1F6AA5?style=for-the-badge)
![Edge TTS](https://img.shields.io/badge/Voice-Edge%20TTS-69F0AE?style=for-the-badge)
![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Lucky: my own JARVIS-style AI assistant in Python. It listens, talks back, remembers your chats and gets things done, all with free tools**

<a href="#-setup"><img src="docs/get-started.svg" alt="Get started: set up Lucky" width="222"></a>

[🚀 Get Started](#-setup) • [🔑 Free Gemini API key](https://aistudio.google.com) • [🐛 Report Bug](https://github.com/atanucsejgec/Jarvis-gemini-api-py/issues/new) • [💡 Request Feature](https://github.com/atanucsejgec/Jarvis-gemini-api-py/issues/new)

</div>

---

## ✨ Features

From the Lucky Tech video **"I Built My Own JARVIS in Python"**.

### 🛠️ Gets things done

<p align="center"><img src="docs/tools.svg" alt="Gemini function calling: YouTube kholo calls open_website and returns opened https://youtube.com; asking the time calls get_time; a search calls search_web; a reminder calls set_reminder and returns reminder set for 10 minutes" width="100%"></p>

* **Opens websites**: "YouTube kholo" → `open_website("youtube.com")`
* **Tells the time**: `get_time()` → "Monday, 14 December 2026, 09:41 PM"
* **Searches Google**: `search_web("python tutorial")`
* **Sets reminders**: `set_reminder(10, "paani")`; when the time comes the reminder shows in orange and is spoken
* Uses Gemini **function calling**: the model picks which Python function to run

### 🎙️ Listens and talks back

<p align="center"><img src="docs/voice.svg" alt="The mic records 5 seconds as a 16 kHz mono WAV, Gemini writes exactly what was said, Lucky answers and saves both turns to memory.json, and edge-tts makes reply.mp3 with the hi-IN-SwaraNeural voice, which pygame plays" width="100%"></p>

* Press **Speak**: the mic records 5 seconds and Gemini writes down what you said
* Replies in **Hinglish** (Hindi words in English letters), 1–2 sentences
* Speaks with the free Microsoft Edge neural voice **hi-IN-SwaraNeural**

### 🧠 Remembers your chats

* Every turn is saved to `memory.json` and loaded again next time
* The window shows the last messages when it opens

### 🪟 A simple window

* Dark customtkinter window: type and press **Send** (or Enter), or press **Speak**
* Status line: Ready, Listening... (5 sec), Thinking..., Speaking...

---

## 📲 Setup

| File | What it does |
|---|---|
| `brain.py` | Gemini brain + memory (`memory.json`) + tasks (open sites, time, search, reminders) using function calling |
| `voice.py` | Listen (mic → Gemini → text) and speak (Edge neural voice) |
| `app.py` | The window app (customtkinter): type or press **Speak** |

1. Install Python 3.10+ and VS Code.
2. Get a free Gemini API key: [aistudio.google.com](https://aistudio.google.com) → Get API key → Create API key.
3. Copy `.env.example` to `.env` and paste your key after `GEMINI_API_KEY=`.
   Never share `.env` and never put the key in your code (`.gitignore` keeps it out of Git).
4. In a terminal in this folder:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate            # Windows
   source .venv/bin/activate         # Mac/Linux
   pip install -r requirements.txt
   ```
5. Run: `python brain.py` (text chat), `python voice.py` (voice test) or `python app.py` (the window).

---

## 🏗️ Tech Stack

<div align="center">

[![My Skills](https://skillicons.dev/icons?i=python,vscode&theme=dark)](https://skillicons.dev)

</div>

| Technology | Purpose |
| --- | --- |
| Python 3.10+ | The assistant |
| google-genai (`gemini-flash-lite-latest`) | Chat, function calling, speech to text |
| customtkinter | The window |
| edge-tts | The voice (`hi-IN-SwaraNeural`) |
| pygame-ce | Plays `reply.mp3` |
| soundcard + numpy | Records the mic (16 kHz mono) |
| python-dotenv | Reads `GEMINI_API_KEY` from `.env` |

---

## 🗺️ Architecture

```mermaid
flowchart LR
    A([🧑 You]) -->|type / Speak| B[app.py<br/>customtkinter]
    B -->|listen 5 s| C[voice.py]
    C -->|WAV| D[Gemini<br/>gemini-flash-lite-latest]
    D -->|text| B
    B -->|ask| E[brain.py<br/>chat + TOOLS]
    E <--> D
    E -->|function call| F[open_website · get_time<br/>search_web · set_reminder]
    E --> G[(memory.json)]
    B -->|speak| H[edge-tts → reply.mp3 → pygame]

    style D fill:#8AB4F8,color:#000
    style E fill:#69F0AE,color:#000
    style F fill:#4FC3F7,color:#000
    style H fill:#FFB74D,color:#000
```

---

## 📁 Project Structure

```text
Jarvis-gemini-api-py/
├── app.py             # the window: chat box, status, Send, Speak, reminders
├── brain.py           # Gemini chat, the four tools, memory.json
├── voice.py           # listen() and speak()
├── requirements.txt
├── .env.example       # copy to .env and add your key
└── docs/              # README pictures (animated SVG)
```

---

## 🚀 How to Use

1. `python app.py`
2. Type a message and press **Send** (or Enter), or press **Speak** and talk for 5 seconds
3. Try: "YouTube kholo", "Time kya hua?", "Python tutorial search karo", "10 minute baad paani yaad dilana"
4. In `python brain.py` (text chat), type `bye` to stop

---

## ❓ FAQ

**Q: I see a 429 error.**
The free tier has a per-minute limit. Wait a minute and try again.

**Q: tkinter is missing on Linux.**
`sudo apt install python3-tk`

**Q: Does the voice work offline?**
No. The voice uses Microsoft Edge's online TTS (`edge-tts`), so it needs internet. Gemini needs internet too.

**Q: Why pygame-ce?**
It is a drop-in for pygame (`import pygame`).

---

## 👨‍💻 Developer

<div align="center">

**Atanu Biswas**

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/atanucsejgec)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/atanu-biswas-58aa0b28b/)
[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/atanubiswas7450/)

</div>

---

## 🤝 Contributors

<div align="center">

[![Contributors](https://contrib.rocks/image?repo=atanucsejgec/Jarvis-gemini-api-py)](https://github.com/atanucsejgec/Jarvis-gemini-api-py/graphs/contributors)

</div>

---

## 📄 License

Released under the [MIT License](LICENSE).

---

## 🙏 Acknowledgements

* Lucky Tech, for the video this follows
* [Google Gemini API](https://ai.google.dev/)
* [edge-tts](https://github.com/rany2/edge-tts), [customtkinter](https://github.com/TomSchimansky/CustomTkinter), [pygame-ce](https://pyga.me/)

Inspired by JARVIS from Marvel's Iron Man; a fan project, not affiliated with Marvel or Disney.

---

<div align="center">

⭐ If you like Lucky, please star the repository! ⭐

[🚀 Get Started](#-setup) • [🔑 Free Gemini API key](https://aistudio.google.com)

</div>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:4FC3F7,100:69F0AE&height=120&section=footer&animation=fadeIn" width="100%"/>
</p>
