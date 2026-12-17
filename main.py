import os

ENTRY = "I didn't vanish, I eloped with a bus-stop puddle — after three bent ribs and one gust flipping me inside-out, horizontal felt like early retirement."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
