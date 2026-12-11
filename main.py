"""Play a five-letter word game in the terminal."""

from __future__ import annotations

import argparse
import random
import sys
from collections import Counter
from pathlib import Path
from typing import Callable

WORD_FILE = Path(__file__).with_name("words.txt")
MAX_GUESSES = 6
COLORS = {"G": "\033[42;30m", "Y": "\033[43;30m", "-": "\033[47;30m"}
RESET = "\033[0m"


def evaluate_guess(guess: str, target: str) -> str:
    """Return G/Y/- feedback, accounting for repeated letters."""
    guess, target = guess.lower(), target.lower()
    if len(guess) != len(target):
        raise ValueError("Guess and target must have the same length.")
    result = ["-"] * len(target)
    remaining = Counter(target)
    for index, (letter, answer_letter) in enumerate(zip(guess, target)):
        if letter == answer_letter:
            result[index] = "G"
            remaining[letter] -= 1
    for index, letter in enumerate(guess):
        if result[index] == "-" and remaining[letter] > 0:
            result[index] = "Y"
            remaining[letter] -= 1
    return "".join(result)


def render_guess(guess: str, feedback: str, color: bool = True) -> str:
    """Format a guess with optional ANSI backgrounds."""
    if len(guess) != len(feedback):
        raise ValueError("Guess and feedback lengths differ.")
    if not color:
        return " ".join(f"{letter.upper()}:{mark}" for letter, mark in zip(guess, feedback))
    return " ".join(
        f"{COLORS[mark]} {letter.upper()} {RESET}"
        for letter, mark in zip(guess, feedback)
    )


def play(
    answer: str | None = None,
    input_fn: Callable[[str], str] = input,
    color: bool = True,
) -> bool:
    """Play one round; return whether the answer was guessed."""
    words = [word.strip().lower() for word in WORD_FILE.read_text().splitlines() if word.strip()]
    target = answer.lower() if answer else random.choice(words)
    if target not in words:
        raise ValueError("Answer must be present in words.txt.")
    for attempt in range(1, MAX_GUESSES + 1):
        guess = input_fn(f"Guess {attempt}/{MAX_GUESSES}: ").strip().lower()
        if len(guess) != len(target) or not guess.isalpha():
            print(f"Enter exactly {len(target)} letters.")
            continue
        feedback = evaluate_guess(guess, target)
        print(render_guess(guess, feedback, color))
        if feedback == "G" * len(target):
            print("You got it!")
            return True
    print(f"The word was {target}.")
    return False


def main() -> None:
    """Parse options and start the game."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--answer", help=argparse.SUPPRESS)
    args = parser.parse_args()
    try:
        play(answer=args.answer, color=sys.stdout.isatty())
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
