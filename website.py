import requests
import threading
import tkinter as tk
from tkinter import ttk, messagebox
import os

# -------------------- CONFIG --------------------
BG = "#0f0c29"
CARD = "#1b1740"
ACCENT = "#8b5cf6"
TEXT = "#ffffff"

# -------------------- APP --------------------
app = tk.Tk()
app.title("TikTok Downloader")
app.geometry("360x640")
app.resizable(False, False)
app.configure(bg=BG)

# -------------------- STYLES --------------------
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Purple.Horizontal.TProgressbar",
    troughcolor=CARD,
    background=ACCENT,
    thickness=10,
)

# -------------------- FUNCTIONS --------------------
def download_video():
    url = entry.get().strip()
    if not url:
        messagebox.showerror("Error", "Paste a TikTok link")
        return

    status.config(text="Connecting...")
    progress["value"] = 0
    app.update()

    def task():
        try:
            api = "https://www.tikwm.com/api/"
            headers = {"User-Agent": "Mozilla/5.0"}

            r = requests.post(api, data={"url": url}, headers=headers)
            r.raise_for_status()
            data = r.json()

            if not data.get("data") or not data["data"].get("play"):
                raise Exception("Video not found")

            video_url = data["data"]["play"]
            response = requests.get(video_url, headers=headers, stream=True)
            response.raise_for_status()

            total = int(response.headers.get("content-length", 0))
            downloaded = 0

            path = os.path.join(os.getcwd(), "tiktok_no_watermark.mp4")

            with open(path, "wb") as f:
                for chunk in response.iter_content(1024):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        percent = (downloaded / total) * 100
                        progress["value"] = percent
                        status.config(text=f"Downloading {int(percent)}%")
                        app.update()

            status.config(text="✅ Done!")
            messagebox.showinfo("Saved", "Video downloaded!")

        except Exception as e:
            status.config(text="❌ Error")
            messagebox.showerror("Error", str(e))

    threading.Thread(target=task, daemon=True).start()

# -------------------- UI --------------------
card = tk.Frame(app, bg=CARD)
card.place(relx=0.5, rely=0.5, anchor="center", width=320, height=520)

tk.Label(
    card,
    text="TikTok",
    fg=TEXT,
    bg=CARD,
    font=("Segoe UI", 24, "bold"),
).pack(pady=(30, 0))

tk.Label(
    card,
    text="No Watermark Downloader",
    fg="#b3b3ff",
    bg=CARD,
    font=("Segoe UI", 10),
).pack(pady=(0, 25))

# Wider entry box
entry = tk.Entry(
    card,
    font=("Segoe UI", 12),
    bg="#2a255f",
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat",
    justify="center",
    width=30
)
entry.pack(pady=10, ipady=12)

tk.Button(
    card,
    text="Download",
    bg=ACCENT,
    fg="white",
    font=("Segoe UI", 13, "bold"),
    relief="flat",
    activebackground="#7c3aed",
    command=download_video,
).pack(pady=25, ipadx=40, ipady=12)

progress = ttk.Progressbar(
    card,
    style="Purple.Horizontal.TProgressbar",
    length=260,
)
progress.pack(pady=20)

status = tk.Label(
    card,
    text="Waiting for link…",
    fg="#ccccff",
    bg=CARD,
    font=("Segoe UI", 10),
)
status.pack()

# Footer updated
tk.Label(
    app,
    text="Made by Vynx",
    fg="#6666aa",
    bg=BG,
    font=("Segoe UI", 9),
).pack(side="bottom", pady=12)

app.mainloop()