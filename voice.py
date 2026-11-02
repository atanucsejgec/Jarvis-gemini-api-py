# voice.py - Lucky ke kaan (listen) aur aawaz (speak)
import asyncio, io, wave
import edge_tts, numpy as np, pygame, soundcard as sc
from google.genai import types
from brain import client

VOICE = "hi-IN-SwaraNeural"        # free Microsoft Edge voice
RATE = 16000

def listen(seconds=5):
    """Mic se 5 second record karo, aur Gemini se text banwao."""
    mic = sc.default_microphone()
    audio = mic.record(samplerate=RATE, numframes=RATE * seconds, channels=1)
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
    r = client.models.generate_content(model="gemini-flash-lite-latest", contents=[
        types.Part.from_bytes(data=buf.getvalue(), mime_type="audio/wav"),
        "Write exactly what is said, in English letters. Only the words."])
    return (r.text or "").strip()

def speak(text):
    """Text ko aawaz mein bolo."""
    asyncio.run(edge_tts.Communicate(text, VOICE).save("reply.mp3"))
    pygame.mixer.init()
    pygame.mixer.music.load("reply.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.wait(100)
    pygame.mixer.music.unload()

if __name__ == "__main__":
    speak("Namaste! Main Lucky hoon. Kuch boliye.")
    print("You said:", listen())
