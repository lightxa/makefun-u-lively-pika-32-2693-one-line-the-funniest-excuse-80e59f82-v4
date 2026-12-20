import os

LINE = "Calling in sick: I sneezed so hard my smartwatch asked if I'd been in a car crash and offered to call my emergency contact."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
