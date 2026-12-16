import random


players: list[str] = [
    'Alice',
    'bob',
    'Charlie',
    'dylan',
    'Emma',
    'Gregory',
    'john',
    'kevin',
    'Liam'
]


def main() -> None:
    print("=== Game Data Alchemist ===")
    print()

    print(f"Initial list of players: {players}")
    all_capitalized: list[str] = [player.capitalize() for player in players]
    print(f"New list with all names capitalized: {all_capitalized}")
    only_capitalized: list[str] = [
        player for player in players if player == player.capitalize()
    ]
    print(f"New list of capitalized names only: {only_capitalized}")
    print()

    score: dict[str, int] = {
        player: random.randint(1, 1000) for player in all_capitalized
    }
    print(f"Score dict: {score}")
    score_average = round(sum(score.values()) / len(score), 2)
    print(f"Score average is {score_average}")
    high_score = {
        player: score[player] for player in score.keys()
        if score[player] > score_average
    }
    print(f"High scores: {high_score}")


if __name__ == "__main__":
    main()
