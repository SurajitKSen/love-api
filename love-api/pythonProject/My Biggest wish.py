import time
import sys

def my_Biggest_wish():
    wish = [
        "Na kabhi mai usse phir milu 💔",
        "Na kabhi ishq ka naam lu.. 😭",
        "Na mujhe phir se ho ashiqui 🩹💔🤕",
        "Dua kijiye 🙏"
    ]

    delays = [0.8, 0.1, 0.1, 0.1]

    print("")
    time.sleep(1.2)

    for i, line in enumerate(wish):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.1)
        print()
        time.sleep(delays[i])


my_Biggest_wish()
