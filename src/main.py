from core.garud import Garud


def main():
    garud = Garud()
    garud.start()

    while True:
        command = input("You: ").strip().lower()

        if command == "hello":
            print("Garud: Hello! How can I help you?")

        elif command == "version":
            print(f"Garud: I am GARUD {garud.version}")

        elif command == "exit":
            print("Garud: Goodbye!")
            break

        else:
            print("Garud: Sorry, I don't understand that command.")


if __name__ == "__main__":
    main()