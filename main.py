import os

# The stand full of identical black umbrellas makes the vanishing instantly visual.
# The bent rib is the one identifying detail only the real owner should know.
# Ending on going home with someone else turns a lost item into a jealous breakup threat.
TEXT = "I didn't vanish. I'm in the cafe stand between six identical black umbrellas, and if you can't spot my bent rib, I'm going home with someone else."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
