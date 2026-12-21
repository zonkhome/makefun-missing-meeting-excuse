"""Entry for 'The Funniest Excuse for Missing a Meeting' (make.fun)."""

import os

TEXT = 'Sorry I missed the meeting — my calendar invited the version of me who still believed in Mondays.'


def write_entry(text):
    """Write the entry text to /output/entry.txt, falling back to the
    current directory when /output cannot be created or written."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    write_entry(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
