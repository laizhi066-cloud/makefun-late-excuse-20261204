import os

TEXT = "Sorry I'm late — my calendar invited my alarm clock, my alarm clock invited my bed, and they all agreed to start without me."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
