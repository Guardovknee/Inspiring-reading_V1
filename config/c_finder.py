import os


for root, dirs, files in os.walk("."):

    for d in dirs:
        if "с" in d:
            print(f"[Папка] {os.path.join(root, d)}")

    for f in files:
        if "с" in f:
            print(f"[Файл] {os.path.join(root, f)}")

    for f in files:
        if f.endswith(".py"):
            try:
                with open(os.path.join(root, f), encoding="utf-8") as file:
                    for i, line in enumerate(file, 1):
                        if "с" in line:
                            print(f"[В коде] {os.path.join(root, f)}:{i} -> {line.strip()}")
            except:
                pass
