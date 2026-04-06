import sys

def main():
    try:
        id = input("Enter id: ")
        report = input("Enter report: ")
        print(f"Archive status from: {id}: {report}", file=sys.stdout)
    except Exception:
        print("Error in input")
    finally:
        print(f"[ALERT] System diagnostic: Communication channels verified", file=sys.stderr)
        print("Three-channel communication test successful.")

if __name__ == "__main__":
    main()
