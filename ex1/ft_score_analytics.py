import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    args: list[str] = sys.argv
    numbers_list: list[int] = []
    for arg in args[1:]:
        try:
            numbers_list.append(int(arg))
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    players = len(numbers_list)
    if players == 0:
        print(f"No scores provided. "
              f"Usage: python3 {args[0]} <score1> <score2> ...")
    else:
        print(f"Scores processed: {numbers_list}")
        print(f"Total players: {players}")
        print(f"Total score: {sum(numbers_list)}")
        print(f"Average score: {sum(numbers_list) / len(numbers_list)}")
        print(f"High score: {max(numbers_list)}")
        print(f"Low score: {min(numbers_list)}")
        print(f"Score range: {max(numbers_list) - min(numbers_list)}")
    print()


if __name__ == "__main__":
    main()
