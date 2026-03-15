import sys
import time


def slow_print(text, delay=0.01):
    """Prints text with a typewriter effect."""
    for char in text:
        sys.stdout.write(char)
        time.sleep(delay)
    print()

def get_choice(options):
    """Validates user input against a list of valid options."""
    while True:
        choice = input("\n> ").strip().lower()
        if choice in options:
            return choice
        print(f"Invalid command. Please choose: {', '.join(options)}")