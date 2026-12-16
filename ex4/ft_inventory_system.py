import sys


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


def get_most(inventory: dict[str, int]) -> tuple[str, int]:
    most_key = ""
    most_value = 0
    first = True
    for key in inventory.keys():
        if first or inventory[key] > most_value:
            most_key = key
            most_value = inventory[key]
            first = False
    return most_key, most_value


def get_least(inventory: dict[str, int]) -> tuple[str, int]:
    least_key = ""
    least_value = 0
    first = True
    for key in inventory.keys():
        if first or inventory[key] < least_value:
            least_key = key
            least_value = inventory[key]
            first = False
    return least_key, least_value


def main() -> None:
    print("=== Inventory System Analysis ===")
    argv: list[str] = sys.argv
    inventory: dict[str, int] = {}
    item_list: list[str] = []
    for data in argv[1:]:
        try:
            parts: list[str] = ft_split(data, ":")
            name, qty = parts
            if name in inventory.keys():
                print(f"Redundant item '{name}' - discarding")
                continue
            inventory[name] = int(qty)
            item_list += [name]
        except ValueError as e:
            if len(parts) != 2:
                print(f"Error - invalid parameter '{data}'")
            else:
                print(f"Quantity error for '{name}': {e}")
            continue

    print(f"Got inventory: {inventory}")
    print(f"Item list: {item_list}")
    print(f"Total quantity of the {len(inventory.keys())} "
          f"items: {sum(inventory.values())}")
    for key in inventory.keys():
        scope_of_use = round(100 * inventory[key] / sum(inventory.values()), 1)
        print(f"Item {key} represents {scope_of_use}%")
    most_key, most_value = get_most(inventory)
    least_key, least_value = get_least(inventory)
    print(f"Item most abundant: {most_key} with quantity {most_value}")
    print(f"Item least abundant: {least_key} with quantity {least_value}")
    inventory.update({'magic_item': 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
