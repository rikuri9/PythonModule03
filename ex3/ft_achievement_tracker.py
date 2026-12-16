import random


ALL_ACHIEVEMENTS = [
    'Crafting Genius',
    'Strategist',
    'World Savior',
    'Speed Runner',
    'Master Explorer',
    'Treasure Hunter',
    'Unstoppable',
    'Hidden Path Finder',
    'First Steps',
    'Collector Supreme',
    'Untouchable',
    'Sharp Mind',
    'Boss Slayer'
]


def gen_player_achievements() -> set[str]:
    return set(random.sample(ALL_ACHIEVEMENTS, k=random.randint(6, 7)))


def main() -> None:
    print("=== Achievement Tracker System ===")
    print()

    names: list[str] = ["Alice", "Bob", "Charlie", "Dylan"]
    players: list[tuple[str, set[str]]] = []
    for name in names:
        players += [(name, gen_player_achievements())]
    distinct: set[str] = set()
    common: set[str] = set(ALL_ACHIEVEMENTS)
    for name, achievements in players:
        print(f"Player {name}: {achievements}")
        distinct = distinct.union(achievements)
        common = common.intersection(achievements)
    print()

    print(f"All distinct achievements: {distinct}")
    print()

    print(f"Common achievements: {common}")
    print()

    for name, achievements in players:
        all_others: set[str] = set()
        for other_name, other_achievements in players:
            if name == other_name:
                continue
            all_others = all_others.union(other_achievements)
        print(f"Only {name} has: {achievements.difference(all_others)}")
    print()

    for name, achievements in players:
        missing = set(ALL_ACHIEVEMENTS).difference(achievements)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
