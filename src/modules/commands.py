def execute(command, garud):
    command = command.strip().lower()

    if command == "hello":
        print("Garud: Hello! How can I help you?")

    elif command == "version":
        print(f"Garud: I am GARUD {garud.version}")

    elif command == "help":
        print("\nAvailable Commands:")
        print("hello")
        print("version")
        print("help")
        print("exit")

    elif command == "exit":
        print("Garud: Goodbye!")
        return False

    else:
        print("Garud: Sorry, I don't understand that command.")

    return True