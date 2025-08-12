import os
import threading
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from yt_dlp import YoutubeDL

# ====== Fungsi Download ======
def download_media(url, audio_only, out_dir, progress_var, window):
    def hook(d):
        if d['status'] == 'downloading':
            percent = d.get('_percent_str', '0.0%').replace('%', '')
            try:
                progress_var.set(float(percent))
                window.update_idletasks()
            except:
                pass

    ydl_opts = {
        "outtmpl": os.path.join(out_dir, "%(title)s-%(id)s.%(ext)s"),
        "quiet": True,
        "no_warnings": True,
        "progress_hooks": [hook],
    }

    if audio_only:
        ydl_opts.update({
            "format": "bestaudio/best",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        })
    else:
        ydl_opts.update({"format": "best"})

    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        messagebox.showinfo("Sukses", "Download selesai!")
    except Exception as e:
        messagebox.showerror("Error", f"Gagal download:\n{e}")

# ====== Fungsi Start Download ======
def start_download():
    url = url_entry.get().strip()
    if not url:
        messagebox.showwarning("Peringatan", "Masukkan URL TikTok / YouTube / Instagram!")
        return

    out_dir = filedialog.askdirectory(title="Pilih Folder Simpan")
    if not out_dir:
        return

    audio_only = format_choice.get() == "MP3 (Audio)"
    progress_var.set(0)

    threading.Thread(target=download_media, args=(url, audio_only, out_dir, progress_var, root), daemon=True).start()

# ====== GUI ======
root = tk.Tk()
root.title("Universal Downloader - TikTok / YouTube / Instagram")
root.geometry("450x280")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

style = ttk.Style(root)
style.theme_use("clam")
style.configure("TLabel", background="#1e1e1e", foreground="white", font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=5)
style.configure("TCombobox", font=("Segoe UI", 10))
style.configure("Horizontal.TProgressbar", thickness=15)

ttk.Label(root, text="Masukkan URL (TikTok / YouTube / Instagram):").pack(pady=10)
url_entry = ttk.Entry(root, width=45)
url_entry.pack()

ttk.Label(root, text="Pilih Format:").pack(pady=10)
format_choice = ttk.Combobox(root, values=["MP4 (Video)", "MP3 (Audio)"], state="readonly")
format_choice.current(0)
format_choice.pack()

progress_var = tk.DoubleVar()
progress_bar = ttk.Progressbar(root, variable=progress_var, maximum=100, style="Horizontal.TProgressbar")
progress_bar.pack(pady=15, fill="x", padx=20)

download_btn = ttk.Button(root, text="Download", command=start_download)
download_btn.pack(pady=10)

root.mainloop()
