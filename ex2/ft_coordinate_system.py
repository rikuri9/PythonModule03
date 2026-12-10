import math


def get_player_pos() -> None:
    pos: tuple = input("Enter new coordinates as floats in format 'x,y,z': ")
    print(f"{pos[0]}")


def main() -> None:
    print("=== Game Coordinate System ===")
    get_player_pos()


if __name__ == "__main__":
    main()
