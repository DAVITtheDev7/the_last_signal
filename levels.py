import random
from utils import slow_print, get_choice


def level_one_lab(player):
    slow_print("\n[STAGE 1: THE ABANDONED LAB]")
    slow_print("The air smells of ozone. Dr. Voss's terminal is flickering.")
    slow_print("Actions: (1) Search desk, (2) Use Thermal Scanner, (3) Download Security Logs")

    choice = get_choice(["1", "2", "3"])

    if choice == "1":
        slow_print("You find a hidden compartment! Inside is a 'Voss-ID Chip'. +10 Points.")
        player['score'] += 10
        player['inventory'].append("Voss-ID Chip")
    elif choice == "2":
        slow_print("Activating Thermal Vision...")
        # Skill check logic
        success = random.choice([True, False])
        if success:
            slow_print("You see glowing fingerprints on the wall. A secret safe opens! +15 Points.")
            player['score'] += 15
            player['inventory'].append("Safe Key")
        else:
            slow_print("The scanner glitches out. Your vision blurs. -10 Health.")
            player['health'] -= 10
    else:
        slow_print("The logs show a hooded figure. You recognize a tattoo: 'The Syndicate'. +5 Points.")
        player['score'] += 5


def level_two_puzzle(player):
    if player['health'] <= 0: return
    slow_print("\n[STAGE 2: THE DATA NEXUS]")
    slow_print("To trace the signal, you must tune the radio frequency to the 'Golden Ratio'.")

    attempts = 3
    while attempts > 0:
        try:
            val = float(input(f"TUNE FREQUENCY (Attempts left: {attempts}) > "))
            if 1.5 <= val <= 1.7:
                slow_print("SIGNAL LOCKED. The coordinates lead to a Neon Alley. +20 Points.")
                player['score'] += 20
                return
            else:
                attempts -= 1
                slow_print("STATIC... Frequency out of range.")
        except ValueError:
            print("Numeric input required.")

    slow_print("The system overheats. You are forced to bypass with brute force. -20 Health.")
    player['health'] -= 20


def level_three_interrogation(player):
    if player['health'] <= 0: return
    slow_print("\n[STAGE 3: THE NEON ALLEY]")
    slow_print("Jax is pinned against the wall. His 'Neuro-Link' is open.")

    # Creative Task: Branching dialogue based on items found in Level 1
    slow_print("How do you break him?")
    options = ["a", "p"]
    print("(A) Aggressive interrogation")
    print("(P) Persuade with logic")

    if "Voss-ID Chip" in player['inventory']:
        print("(S) Show him the Voss-ID Chip")
        options.append("s")

    choice = get_choice(options)

    if choice == "s":
        slow_print("'How did you get her chip?!' Jax panics and reveals the master's name. +25 Points.")
        player['score'] += 25
    elif choice == "p":
        slow_print("He respects your professionalism and gives you a hint. +10 Points.")
        player['score'] += 10
    else:
        slow_print("Jax fights back! A street brawl ensues. +5 Points, -20 Health.")
        player['health'] -= 20
        player['score'] += 5


def final_confrontation(player):
    if player['health'] <= 0: return
    slow_print("\n[STAGE 4: THE CORE]")
    slow_print("Dr. Voss is being uploaded into the AI. You have seconds.")
    slow_print("(1) Shutdown the Power, (2) Upload the Virus")

    choice = get_choice(["1", "2"])
    if choice == "2" and "Safe Key" in player['inventory']:
        slow_print("The Safe Key allowed you to unlock the Virus Core! Total victory. +30 Points.")
        player['score'] += 30
    else:
        slow_print("You pull the plug. Voss is safe, but the data is lost. +10 Points.")
        player['score'] += 10