def main():
    line = ["[ENTRY 001] New quantum algorithm discovered\n", "[ENTRY 002] Efficiency increased by 347%\n", "[ENTRY 003] Archived by Data Archivist trainee\n"]
    print("Opening file new_discovery.txt")
    try:
        print("connection established\n")
        print("Writing:")
        with open("new_discovery.txt", "w")as file:
            for entries in line:
                file.write(entries)
        print("\nFinished writing, closing ...")
    except Exception:
        print("Error opening file")

if __name__ == "__main__":
    main()
