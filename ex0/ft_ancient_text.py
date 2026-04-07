import sys
from typing import IO


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <filename>")
        return

    filename: str = sys.argv[1]

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    file: IO[str] | None = None
    try:
        file = open(filename, "r")

        print("---")
        content: str = file.read()
        print(content, end="")
        print("\n---")

    except Exception as e:
        print(f"Error opening file '{filename}': {e}")

    finally:
        if file:
            file.close()
            print(f"File '{filename}' closed.")


if __name__ == "__main__":
    main()
