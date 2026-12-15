import sys


def main() -> None:
    args: list[str] = sys.argv
    argc: int = len(args)

    print("=== Command Quest ===")
    print(f"Program name: {args[0]}")
    if argc > 1:
        print(f"Arguments recieved: {argc - 1}")
        i: int = 1
        for argument in args[1:]:
            print(f"Arguments {i}: {argument}")
            i += 1
    else:
        print("No arguments provided!")
    print(f"Total arguments: {argc}")
    print()


if __name__ == "__main__":
    main()
