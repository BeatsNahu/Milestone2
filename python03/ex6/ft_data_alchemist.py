import random


INITIAL_PLAYERS: list[str] = [
    "Alice",
    "bob",
    "Charlie",
    "dylan",
    "Emma",
    "Gregory",
    "john",
    "kevin",
    "Liam"
]


def main() -> None:
    print("=== Game Data Alchemist ===")
    print()

    print(f"Initial list of players: {INITIAL_PLAYERS}")

    capitalized_players: list[str] = [
        name.capitalize() for name in INITIAL_PLAYERS
    ]
    print(f"New list with all names capitalized: {capitalized_players}")

    already_capitalized: list[str] = [
        name for name in INITIAL_PLAYERS if name == name.capitalize()
    ]
    print(f"New list of capitalized names only: {already_capitalized}")

    player_scores: dict[str, int] = {
        name: random.randint(0, 1000) for name in capitalized_players
    }

    print()
    score_average: float = round(
        sum(player_scores.values()) / len(player_scores), 2)
    high_scores: dict[str, int] = {
        name: score for name, score in player_scores.items()
        if score > score_average
    }
    print(f"Score dict: {player_scores}")
    print(f"Score average is {score_average}")
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
