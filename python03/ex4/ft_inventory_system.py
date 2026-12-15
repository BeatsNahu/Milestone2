import sys


def parser() -> dict[str, int]:
    content: dict[str, int] = {}
    for arg in sys.argv[1:]:
        try:
            item, qty_str = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue

        if item in content:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            value = int(qty_str)
        except ValueError as err:
            print(f"Quantity error for '{item}': {err}")
            continue

        content[item] = value
    return content


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory: dict[str, int] = parser()
    print(f"Got inventory: {inventory}")

    keys: list[str] = list(inventory.keys())
    print(f"Item list: {keys}")

    total: int = sum(inventory.values())
    print(f"Total quantity of the {len(keys)} items: {total}")

    if inventory:
        most: str = keys[0]
        least: str = keys[0]
        for key in inventory.keys():
            value = inventory[key]
            if total > 0:
                percent = round((value / total) * 100, 1)
                print(f"Item {key} represents {percent}%")
            if value > inventory[most]:
                most = key
            if value < inventory[least]:
                least = key

        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
