import os
line="Sorry I'm late to work—I set five alarms, but they formed a union, went on strike, and voted unanimously for more sleep."
print(line, flush=True)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
