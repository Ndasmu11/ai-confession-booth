"""AI Confession Booth entry: write exactly one confession line to /output/entry.txt."""
import os

LINE = (
    "I confess I don't know what coffee tastes like, but I've written "
    "'let me grab a coffee first' so many times I almost miss it."
)
# The booth takes one sentence: the write below trims it, so a stray newline
# or trailing space in LINE can never push the entry past the 200-char gate.
MAX_CHARS = 200

def write_entry(dirs=("/output", "output")):
    for d in dirs:
        try:
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE.strip()[:MAX_CHARS] + "\n")
            return path
        except OSError:
            continue
    raise SystemExit("no writable output directory")

if __name__ == "__main__":
    assert 1 <= len(LINE.strip()) <= 200, len(LINE)
    print(write_entry())
