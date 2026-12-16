import sys
import typing


def get_file(archive: str) -> typing.IO[str] | None:
    try:
        print(f"Accessing file '{archive}'")
        file = open(archive, "r")
        return file
    except (OSError) as err:
        print(f"Error opening file '{archive}': {err}")
        return None


def show_content(file: typing.IO[str]) -> None:
    print("---\n")
    print(file.read())
    print("\n---")


def new_file(content: str) -> None:
    print("\nTransform data:")
    '''
    creo un archivo nuevo en base a lo que tenia
    en el archivo anterior(content)
    '''
    show_content(content)
    store = input("Enter new file name (or empty): ")
    if store is None:
        print("Not saving data.")
        return
    else:
        '''
        guardo el content en store, si existe lo reemplazo
        si no existe lo creo
        '''
        print(f"Data saved in file '{store}'")


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    print("=== Cyber Archives Recovery ===")
    archive: str = sys.argv[1]
    file: typing.IO[str] | None = get_file(archive)
    if file is None:
        return
    show_content(file)
    content: str = file
    file.close()
    print(f"File '{archive}' closed")


if __name__ == "__main__":
    main()