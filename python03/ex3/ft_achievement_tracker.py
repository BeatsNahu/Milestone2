import random


ALL_ACHIEVEMENTS: list[str] = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
    "Hidden Path Finder"
]


def gen_player_achievements() -> set[str]:
    n_achievement = random.randint(5, 9)
    player_set: set[str] = set(random.sample(ALL_ACHIEVEMENTS, n_achievement))
    return player_set


def show_distinc(players: list[tuple[str, set[str]]]) -> None:
    distinc: set[str] = set()
    for name, achievements in players:
        distinc = distinc.union(achievements)
    print(f"All distinct achievements: {distinc}")


def show_common(players: list[tuple[str, set[str]]]) -> None:
    common: set[str] = set(ALL_ACHIEVEMENTS)
    for name, achievements in players:
        common = common.intersection(achievements)
    print(f"Common achievements: {common}")


def show_only(players: list[tuple[str, set[str]]]) -> None:
    for name, achievements in players:
        only = achievements
        for other_name, other_ach in players:
            if other_name != name:
                only = only.difference(other_ach)
        print(f"Only {name} has: {only}")


def show_missing(players: list[tuple[str, set[str]]]) -> None:
    for name, achievements in players:
        missing = (set(ALL_ACHIEVEMENTS).difference(achievements))
        print(f"{name} is missing: {missing}")


def main() -> None:
    print("=== Achievement Tracker System ===")
    print()

    names: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]
    players: list[tuple[str, set[str]]] = []
    for name in names:
        achievements: set[str] = gen_player_achievements()
        players.append((name, achievements))
        print(f"Player {name}: {achievements}")
    print()

    show_distinc(players)
    print()

    show_common(players)
    print()

    show_only(players)
    print()

    show_missing(players)
    print()


if __name__ == "__main__":
    main()
