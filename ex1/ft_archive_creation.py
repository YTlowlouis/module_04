import sys
from typing import IO


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <filename>")
        return

    old_filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")

    file_in: IO[str] | None = None
    original_content: list[str] = []
    try:
        file_in = open(old_filename, "r")
        print(f"Accessing file '{old_filename}'\n---")
        for line in file_in:
            print(line, end="")
            original_content.append(line.rstrip('\n'))
        print("\n---")
    except Exception as e:
        print(f"Error opening file '{old_filename}': {e}")
        return
    finally:
        if file_in:
            file_in.close()
            print(f"File '{old_filename}' closed.")

    print("\nTransform data:\n---")
    transformed_lines: list[str] = []
    for line in original_content:
        new_line: str = line + "#"
        print(new_line)
        transformed_lines.append(new_line)
    print("---")

    new_filename: str = input("Enter new file name (or empty): ")

    if not new_filename:
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")
    file_out: IO[str] | None = None
    try:
        file_out = open(new_filename, "w")
        for line in transformed_lines:
            file_out.write(line + "\n")
        print(f"Data saved in file '{new_filename}'.")
    except Exception as e:
        print(f"Error saving file '{new_filename}': {e}")
    finally:
        if file_out:
            file_out.close()


if __name__ == "__main__":
    main()
