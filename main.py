import os
SENTENCE = "My umbrella didn't break \u2014 it filed for divorce mid-storm, citing irreconcilable differences with the wind, and left me the rain in the settlement."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE + "\n")
print(SENTENCE)
