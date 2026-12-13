"""Write the one-line entry, failing fast if it breaks the 120-char gate."""

import os

ENTRY = "I taught my AI coworker the lunch rota Monday; by Friday it had traded my sandwich slot and owed Dave two coffees."


def main():
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError("entry must be 1 to 120 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
