import os
import json
import shutil
import datetime
import traceback
from pathlib import Path
from tkinter import filedialog

current_folder = Path(__file__).parent
script_path = Path(__file__).resolve()
print("Current Directory:", current_folder)
default_settings = {
    "extensions": {
        "images": [".jpg", ".jpeg", ".jpe", ".jfif", ".jif", ".png", ".gif", ".wbep", ".avif", ".jxl", ".bmp", ".psd", ".ico", 
                    ".tiff", ".tif", "heic", "heif", ".jxl", 
                    ".svg", ".ai", ".eps", 
                    ".raw", ".cr2", ".nef", ".arw", ".dng", ".orf", ".rw2",
                    ".psd", ".xcf" ],
        "word": [".doc", ".docx", ".odt", ".rtf"],
        "excel": [".xls", ".xlsx", ".csv", ".ods"],
        "pdf": [".pdf"],
        "ppt": [".ppt", ".pptx", ".odp"],
        "exe": [".exe"],
        "compressed": [".zip", ".7z", ".rar", ".tar", ".gz"],
        "videos": [".mkv", "mp4", ".avi", ".mov", ".webm", ".wmv"],
        "audios": [".mp3", ".aac", ".m4a", ".ogg", ".opus", ".wma", ".webm", ".ac3", ".dts", 
                    ".flac", ".m4a", ".wv", ".tta", 
                    ".wav", ".aif", ".aiff", ".dsd", ".dff", ".dsf",
                    ".amr", ".gsm", ".dvf", ".vox", ".mid", ".midi", ".cda"],
        },

    "path_folder": current_folder
}

def logs():
    os.makedirs("logs", exist_ok=True)
    current_day = datetime.date.today()
    current_day += ".txt"
    with open(current_day, "a"):
        json.load()

def load_settings():
    if not os.path.exists("settings.json"):
        print("Settings not found! applying default settings")
        return default_settings

    with open("settings.json", "r") as i:
        return json.load(i)

def improved_organize(folder_path):
    path = Path(folder_path)
    print(f"Current path: {path}")
    for files in path.iterdir():
        if files.is_file() and files.resolve() != script_path:
            file_ext = files.suffix.lower()
            for category, extensions in default_settings["extensions"].items():
                if file_ext in extensions:
                    folder_dest = path / category
                    print(f"moving {files.name} to {folder_dest}")
                    folder_dest.mkdir(exist_ok=True)
                    shutil.move(str(files), str(folder_dest / files.name)) #reminder: add logs
                    break


print("Maro's File Organizer")   
while True:
    while True:
        option = input("press enter to choose the folder\n")
        folder = filedialog.askdirectory(title="choose a folder")
        print(f"path chosen: {folder}")
        improved_organize(folder)