import sys
import typing


def read_file(filename: str) -> str:
    file: typing.IO[str] = open(filename, "r")
    content: str = file.read()
    file.close()
    return content


def show_content(content: str) -> None:
    print("---\n")
    print(content)
    print("\n---")


def create_file(content: str) -> None:
    print("\nTransform data:")

    lines: list[str] = content.splitlines()
    transformed: str = "\n".join(f"{line}#" for line in lines)
    show_content(transformed)

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    user_input: str = sys.stdin.readline()
    store: str = user_input.strip("\r\n")
    if store == "":
        print("Not saving data.")
        return
    else:
        try:
            print(f"Saving data to '{store}'")
            new_file: typing.IO[str] = open(store, "w")
            new_file.write(transformed)
            new_file.close()
            print(f"Data saved in file '{store}'.")
        except OSError as err:
            sys.stderr.write(f"[STDERR] Error opening file '{store}': {err}\n")
            sys.stderr.flush()
            print("Data not saved.")
            return


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery & Preservation ===")
    filename: str = sys.argv[1]
    try:
        print(f"Accessing file '{filename}'")
        content: str = read_file(filename)
        show_content(content)
        print(f"File '{filename}' closed.")
    except OSError as err:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {err}\n")
        sys.stderr.flush()
        return

    create_file(content)


if __name__ == "__main__":
    main()
