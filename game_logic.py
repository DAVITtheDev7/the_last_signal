from utils import slow_print


def initialize_game():
    """Returns the starting state of the player."""
    return {
        "score": 0,
        "health": 50,
        "inventory": [],
    }


def display_status(player):
    """Shows current player stats."""
    print("-" * 30)
    print(f"SCORE: {player['score']} | HEALTH: {player['health']}")
    print(f"INVENTORY: {', '.join(player['inventory']) if player['inventory'] else 'Empty'}")
    print("-" * 30)


def calculate_ending(player):
    """Determines the final narrative outcome based on score."""
    slow_print("\nCASE SUMMARY:")
    if player['health'] <= 0:
        return "LOST IN THE NEON: Your investigation ended abruptly. Astra Prime swallowed you whole."

    if player['score'] >= 40:
        return "MASTER DETECTIVE: You exposed the conspiracy and saved Dr. Voss. The city has a hero."
    elif player['score'] >= 20:
        return "SURVIVOR: You found some truth, but the masterminds escaped. Watch your back."
    else:
        return "COLD CASE: You survived, but the mystery of 'The Last Signal' remains unsolved."