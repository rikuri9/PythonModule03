import math


def get_player_pos() -> (float, float, float):
    while True:
        pos: str = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x_str, y_str, z_str = pos.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        try:
            x, y, z = float(x_str), float(y_str), float(z_str)
        except ValueError as e:
            print(f"Error on parameter '{e.args}': {e}")
            continue
        return (x, y, z)


def main() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of coordinates")
    first_pos = get_player_pos()
    print(f"Got a first tuple: {first_pos}")

    #print(f"It includes: {}")

    #print(f"Distance to center: {}")
    print("Get a second set of coordinates")

    #print(f"Distance between the 2 sets of coordinates: {}")


if __name__ == "__main__":
    main()
