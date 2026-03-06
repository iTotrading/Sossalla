#!/usr/bin/env python3
"""Lass Claude tanzen! 🕺"""

import time
import os

FRAMES = [
    r"""
     \o/
      |
     / \
    Claude tanzt!
    """,
    r"""
      o/
     /|
     / \
    Claude tanzt!
    """,
    r"""
     \o
      |\
     / \
    Claude tanzt!
    """,
    r"""
      o
     \|/
     / \
    Claude tanzt!
    """,
    r"""
      o/
     /|
      |\
    Claude tanzt!
    """,
    r"""
     \o/
      |
     /|\
    Claude tanzt!
    """,
]

MUSIC = ["♩", "♪", "♫", "♬", "♭", "♯"]

def clear():
    os.system("clear 2>/dev/null" if os.name == "posix" else "cls")

def dance(rounds=3):
    beat = 0
    for _ in range(rounds):
        for frame in FRAMES:
            clear()
            note = MUSIC[beat % len(MUSIC)]
            print(f"\n  {note}  {note}  {note}  {note}  {note}")
            print(frame)
            print(f"  {note}  {note}  {note}  {note}  {note}\n")
            beat += 1
            time.sleep(0.2)
    clear()
    print("\n  ✨  Claude hat getanzt!  ✨\n")

if __name__ == "__main__":
    dance()
