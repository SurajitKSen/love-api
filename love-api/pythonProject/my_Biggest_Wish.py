import time
import sys
import random


def my_Biggest_wish():
    wish = [
        "Na kabhi mai usse phir milu 💔",
        "Na kabhi ishq ka naam lu.. 😭",
        "Na mujhe phir se ho ashiqui 💔",
        "Dua kijiye 🙏"
    ]

    # Adjust these delays to match the song's rhythm
    line_delays = [2.5, 2.0, 2.8, 3.0]  # pause after each line
    char_speeds = [0.12, 0.10, 0.14, 0.18]  # typing speed per line

    print("")
    time.sleep(1.4)

    for i, line in enumerate(wish):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            # Randomize slightly so it feels natural
            time.sleep(char_speeds[i] + random.uniform(-0.03, 0.03))
        print()
        time.sleep(line_delays[i])


my_Biggest_wish()
