import sys
import typing


def read_file(filename: str) -> str:
    file: typing.IO[str] = open(filename, "r")
    try:
        return file.read()
    finally:
        file.close()


def show_content(content: str) -> None:
    print("---\n")
    print(content)
    print("\n---")


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery ===")
    filename: str = sys.argv[1]
    try:
        print(f"Accessing file '{filename}'")
        content: str = read_file(filename)
        show_content(content)
        print(f"File '{filename}' closed.")
    except OSError as err:
        print(f"Error opening file '{filename}': {err}")
        return


if __name__ == "__main__":
    main()
