import sys
from typing import IO


def get_user_input(prompt: str) -> str:
    sys.stdout.write(prompt)
    sys.stdout.flush()
    line = sys.stdin.readline()
    return line.rstrip('\n')


def main() -> None:
    if len(sys.argv) != 2:
        sys.stderr.write(f"[STDERR] Usage: {sys.argv[0]} <filename>\n")
        return

    filename: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")

    file_in: IO[str] | None = None
    content: list[str] = []
    try:
        print(f"Accessing file '{filename}'")
        file_in = open(filename, "r")
        print("---")
        for line in file_in:
            print(line, end="")
            content.append(line.rstrip('\n'))
        print("---")
    except Exception as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
        return
    finally:
        if file_in:
            file_in.close()
            print(f"File '{filename}' closed.")

    print("\nTransform data:\n---")
    for line in content:
        print(f"{line}#")
    print("---")

    new_filename: str = get_user_input("Enter new file name (or empty): ")

    if not new_filename:
        print("Not saving data.")
        return

    print(f"Saving data to '{new_filename}'")
    file_out: IO[str] | None = None
    try:
        file_out = open(new_filename, "w")
        for line in content:
            file_out.write(f"{line}#\n")
        print(f"Data saved in file '{new_filename}'.")
    except Exception as e:
        sys.stderr.write("[STDERR] Error opening file "
                         f"'{new_filename}': {e}\n")
        sys.stderr.write("Data not saved.\n")
    finally:
        if file_out:
            file_out.close()


if __name__ == "__main__":
    main()
