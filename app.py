# app.py - Lucky AI assistant ki window
import threading
import customtkinter as ctk
import brain, voice

ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.title("Lucky AI Assistant")
app.geometry("620x760")

chat_box = ctk.CTkTextbox(app, font=("Noto Sans", 18), wrap="word")
chat_box.pack(fill="both", expand=True, padx=16, pady=(16, 6))
chat_box.tag_config("You", foreground="#4fc3f7")         # naam ke rang
chat_box.tag_config("Lucky", foreground="#69f0ae")
chat_box.tag_config("Reminder", foreground="#ffb74d")
status = ctk.CTkLabel(app, text="Ready", text_color="gray", font=("Noto Sans", 15))
status.pack()
row = ctk.CTkFrame(app, fg_color="transparent")
row.pack(fill="x", padx=16, pady=(6, 16))
entry = ctk.CTkEntry(row, placeholder_text="Type a message...", font=("Noto Sans", 17), height=46)
entry.pack(side="left", fill="x", expand=True)

def show(who, text):
    chat_box.insert("end", who + ": ", who)
    chat_box.insert("end", text + "\n\n")
    chat_box.see("end")

def set_status(text):
    status.configure(text=text)

def reply_to(text):                # background thread: socho, dikhao, bolo
    app.after(0, show, "You", text)
    app.after(0, set_status, "Thinking...")
    reply = brain.ask(text)
    app.after(0, show, "Lucky", reply)
    app.after(0, set_status, "Speaking...")
    voice.speak(reply)
    app.after(0, set_status, "Ready")

def send(event=None):
    text = entry.get().strip()
    if text:
        entry.delete(0, "end")
        threading.Thread(target=reply_to, args=(text,), daemon=True).start()

def listen_and_reply():
    app.after(0, set_status, "Listening... (5 sec)")
    text = voice.listen()
    if text:
        reply_to(text)
    else:
        app.after(0, set_status, "Kuch sunai nahi diya")

def mic():
    threading.Thread(target=listen_and_reply, daemon=True).start()

def reminder(message):             # brain.set_reminder ka time hone par
    app.after(0, show, "Reminder", message)
    voice.speak("Reminder! " + message)

brain.notify = reminder

ctk.CTkButton(row, text="Send", width=86, height=46, command=send).pack(side="left", padx=(8, 0))
ctk.CTkButton(row, text="Speak", width=96, height=46, fg_color="#d03a3a",
              hover_color="#a82d2d", command=mic).pack(side="left", padx=(8, 0))
entry.bind("<Return>", send)

for m in brain.memory[-6:]:        # pichhli baatein dikhao
    show("You" if m["role"] == "user" else "Lucky", m["text"])
show("Lucky", "Namaste! Type kijiye ya Speak dabaiye.")
app.mainloop()
