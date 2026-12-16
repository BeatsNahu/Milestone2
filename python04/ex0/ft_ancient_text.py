import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    else:
        print("=== Cyber Archives Recovery ===")
        archive = sys.argv[1]
        try:
            print(f"Accessing file '{sys.argv[1]}'")
            file = open(archive, "r")
        except (FileExistsError, FileNotFoundError, PermissionError) as err:
            print(f"Error opening file '{archive}': {err}")
            return
        else:
            print("---\n")
            print(file.read())
            print("\n---")
            file.close()
            print(f"File '{archive}' closed")


if __name__ == "__main__":
    main()
