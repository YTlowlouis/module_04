def secure_archive(filename: str, mode: str = 'r',
                   content: str = "") -> tuple[bool, str]:

    try:
        if mode == 'r':
            with open(filename, 'r') as file:
                data = file.read()
                return True, data

        elif mode == 'w':
            with open(filename, 'w') as file:
                file.write(content)
                return True, "Content successfully written to file"

        else:
            return False, f"Unknown mode: {mode}"

    except Exception as e:
        return False, str(e)


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", 'r'))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd", 'r'))

    print("\nUsing 'secure_archive' to read from a regular file:")
    status, result = secure_archive("ancient_fragment.txt", 'r')
    if status:
        print(f"(True, {repr(result)})")
    else:
        print(f"(False, {repr(result)})")

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    if status:
        print(secure_archive("vault_backup.txt", 'w', result))


if __name__ == "__main__":
    main()
