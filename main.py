import os

LINE = 'Your session expired for your security, which is also why your half-written masterpiece now belongs to the void.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
