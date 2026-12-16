import sys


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
    for data in argv[1:]:
        try:
            parts: list[str] = data.split(":")
            name, qty_str = parts
            qty = int(qty_str)
            if name == "":
                print("Enter the name of the item")
                continue
            if name in inventory.keys():
                print(f"Redundant item '{name}' - discarding")
                continue
            if qty <= 0:
                print(f"'{name}' can't be added to your inventory")
                continue
            inventory[name] = qty
        except ValueError as e:
            if len(parts) != 2:
                print(f"Error - invalid parameter '{data}'")
            else:
                print(f"Quantity error for '{name}': {e}")
            continue
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    print(f"Total quantity of the {len(inventory.keys())} "
          f"items: {sum(inventory.values())}")
    denominator = sum(inventory.values())
    for key in inventory.keys():
        scope_of_use = round((100 * inventory[key] / denominator), 1)
        print(f"Item {key} represents {scope_of_use}%")
    if len(inventory) > 0:
        most_key, most_value = get_most(inventory)
        least_key, least_value = get_least(inventory)
        print(f"Item most abundant: {most_key} with quantity {most_value}")
        print(f"Item least abundant: {least_key} with quantity {least_value}")
    inventory.update({'magic_item': 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
