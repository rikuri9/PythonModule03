import math


def ft_split(text: str, sep: str) -> list[str]:
    words = []
    word = ""
    for c in text:
        if c == sep:
            words += [word]
            word = ""
        else:
            word += c
    words += [word]
    return words


def get_player_pos() -> tuple[float, float, float]:
    while True:
        text: str = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        try:
            pos: list[str] = ft_split(text, ",")
        except ValueError:
            print("Invalid syntax")
            continue
        lst = []
        try:
            for p in pos:
                lst += [float(p)]
        except ValueError as e:
            print(f"Error on parameter '{p}': {e}")
            continue
        return lst[0], lst[1], lst[2]


def get_distance(pos1: tuple[float, float, float],
                 pos2: tuple[float, float, float]) -> float:
    return round(math.sqrt((pos2[0] - pos1[0]) ** 2 +
                           (pos2[1] - pos1[1]) ** 2 +
                           (pos2[2] - pos1[2]) ** 2), 4)


def main() -> None:
    print("=== Game Coordinate System ===")
    print()

    print("Get a first set of coordinates")
    first_pos = get_player_pos()
    print(f"Got a first tuple: {first_pos}")
    print(f"It includes: X={first_pos[0]}, Y={first_pos[1]}, Z={first_pos[2]}")
    print(f"Distance to center: {get_distance((0, 0, 0), first_pos)}")
    print()

    print("Get a second set of coordinates")
    second_pos = get_player_pos()
    print(f"Distance between the 2 sets of coordinates: "
          f"{get_distance(first_pos, second_pos)}")


if __name__ == "__main__":
    main()
