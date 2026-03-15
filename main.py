from utils import slow_print
import game_logic
import levels


def run_game():
    slow_print("THE LAST SIGNAL: ASTRA PRIME")

    player = game_logic.initialize_game()

    # Sequence of levels
    levels.level_one_lab(player)
    game_logic.display_status(player)

    levels.level_two_puzzle(player)
    game_logic.display_status(player)

    levels.level_three_interrogation(player)
    game_logic.display_status(player)

    levels.final_confrontation(player)

    # Final conclusion
    result = game_logic.calculate_ending(player)
    slow_print(result)

    print("\nThanks for playing.")


if __name__ == "__main__":
    run_game()