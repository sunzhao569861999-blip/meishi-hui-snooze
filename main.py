import os

# Revised: punchier, more specific final line
LINE = "Fifth snooze? Bold. I've rescheduled your job, your dignity, and this alarm to 'whenever, I guess.'"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
