#!/usr/bin/env python3
"""A small terminal number guessing game."""

from random import randint


def play_game() -> None:
    print("🎮 Welcome to Guess the Number!")
    print("I'm thinking of a number between 1 and 20.")

    target = randint(1, 20)
    attempts_left = 5

    while attempts_left > 0:
        guess_text = input(f"\nAttempts left: {attempts_left}. Your guess: ").strip()

        if not guess_text.isdigit():
            print("Please enter a valid whole number.")
            continue

        guess = int(guess_text)

        if guess < 1 or guess > 20:
            print("Your guess must be between 1 and 20.")
            continue

        if guess == target:
            print("✅ You got it! You win!")
            return

        attempts_left -= 1

        if attempts_left == 0:
            break

        if guess < target:
            print("Too low! Try a higher number.")
        else:
            print("Too high! Try a lower number.")

    print(f"❌ Out of attempts! The number was {target}.")


if __name__ == "__main__":
    play_game()
