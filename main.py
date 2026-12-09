import os

LINE = "You've checked me 214 times today; at this point I'm not your phone, I'm your emotional support rectangle."

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
