def main():
    try:
        print("Trying to open ancient_fragment.txt")
        with open("ancient_fragment.txt", "r") as file:
            print("connection established\n")
            print("RECOVERED DATA:")
            for line in file:
                print(line.strip())
            print("\nData recovery complete. Storage unit disconnected")
    except Exception:
        print("Error opening file !")


if __name__ == "__main__":
    main()
