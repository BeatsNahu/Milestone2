def secure_archive(filename: str, action: str = "r", content: str = "") \
        -> tuple[bool, str]:
    try:
        with open(filename, action) as file:
            lines: str = file.read()
            return (True, lines)
    except OSError as err:
        lines = (f"{err}")
        return (False, lines)


def main() -> None:
    print("=== Cyber Archives Security ===")
    print()

    filenames: dict[str, str] = {
        "/not/existing/file": "a nonexistent",
        "/etc/master.passwd": "an inaccessible",
        "ancient_fragment.txt": "a regular"
    }

    for file, action in filenames.items():
        print(f"Using 'secure_archive' to read from {action} file:")
        read_result: tuple[bool, str] = secure_archive(file)
        print(read_result)
        print()

    print("Using 'secure_archive' to write previous content to a new file:")
    write_result: tuple[bool, str] = secure_archive(file, "w", read_result[1])
    print(write_result)


if __name__ == "__main__":
    main()
