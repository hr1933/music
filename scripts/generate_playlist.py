import json
import os

MUSIC_DIR = "audio"
OUTPUT_FILE = "playlist.json"
EXTENSIONS = (".mp3", ".wav", ".ogg", ".m4a", ".flac")

songs = []
if os.path.isdir(MUSIC_DIR):
    for fname in sorted(os.listdir(MUSIC_DIR)):
        if fname.lower().endswith(EXTENSIONS):
            songs.append({
                "title": os.path.splitext(fname)[0],
                "src": f"{MUSIC_DIR}/{fname}"
            })

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(songs, f, ensure_ascii=False, indent=2)

print(f"Generated playlist.json with {len(songs)} songs.")
