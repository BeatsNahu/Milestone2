def secure_archive(filename: str, action: str = "r", content: str = "") \
        -> tuple[bool, str]:

    if action not in ("r", "w"):
        return (False, f"Invalid action: '{action}'")
    try:
        with open(filename, action) as file:
            if action == "r":
                return (True, file.read())
            else:
                file.write(content)
                return (True, "Content successfully written to file")
    except (OSError, UnicodeDecodeError) as err:
        return (False, str(err))


def main() -> None:
    print("=== Cyber Archives Security ===")
    print()

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))
    print()

    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/shadow"))
    print()

    print("Using 'secure_archive' to read from a regular file:")
    read_result: tuple[bool, str] = secure_archive("ancient_fragment.txt")
    print(read_result)
    print()

    print("Using 'secure_archive' to write previous content to a new file:")
    if read_result[0]:
        write_result: tuple[bool, str] = secure_archive(
            "new_fragment.txt", "w", read_result[1]
        )
        print(write_result)
    else:
        print("Cannot write: previous read failed.")


if __name__ == "__main__":
    main()
