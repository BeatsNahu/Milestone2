import sys
import typing


def open_file(file: str) -> typing.IO[str] | None:
    try:
        print(f"Accessing file '{file}'")
        content = open(file, "r")
        return content
    except (OSError) as err:
        print(f"Error opening file '{file}': {err}")
        return None


def show_content(file: typing.IO[str]) -> None:
    print("---\n")
    print(file.read())
    print("\n---")


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery ===")
    file: str = sys.argv[1]
    file_opened: typing.IO[str] | None = open_file(file)
    if file_opened is None:
        return
    show_content(file_opened)
    file_opened.close()
    print(f"File '{file}' closed")


if __name__ == "__main__":
    main()
