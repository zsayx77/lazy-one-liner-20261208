import os

LINE = "I put 'do nothing' on my calendar and still rescheduled it twice."

def main():
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
