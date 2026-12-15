import math


def get_distance(first: tuple[float, float, float] = (0, 0, 0),
                 second: tuple[float, float, float] = (0, 0, 0)) -> float:

    x1, y1, z1 = first
    x2, y2, z2 = second
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def parser() -> tuple[float, float, float]:
    prompt = "Enter new coordinates as floats in format 'x,y,z': "
    try:
        x_s, y_s, z_s = input(prompt).split(",")
    except ValueError:
        raise ValueError("Invalid syntax")

    xyz: list[float] = []
    for part in (x_s, y_s, z_s):
        value: str = part.strip()
        try:
            xyz.append(float(value))
        except ValueError as err:
            raise ValueError(f"Error on parameter '{value}': {err}")
    return (xyz[0], xyz[1], xyz[2])


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            position: tuple[float, float, float] = parser()
        except ValueError as err:
            print(err)
        else:
            return position


def main() -> None:
    print("=== Game Coordinate System ===")
    print()

    print("Get a first set of coordinates")
    first: tuple[float, float, float] = get_player_pos()
    x, y, z = first
    print(f"Got a first tuple: {first}")
    print(f"It includes: X={x}, Y={y}, Z={z}")

    distance = round(get_distance(first), 4)
    print(f"Distance to center: {distance}")
    print()

    print("Get a second set of coordinates")
    second: tuple[float, float, float] = get_player_pos()
    distance = round(get_distance(first, second), 4)
    print(f"Distance between the 2 sets of coordinates: {distance}")


if __name__ == "__main__":
    main()
