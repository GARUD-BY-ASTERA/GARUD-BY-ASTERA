from datetime import datetime
import platform


def execute(command, garud):
    command = command.strip().lower()

    if command == "hello":
        print("Garud: Hello! How can I help you?")

    elif command == "version":
        print(f"Garud: I am GARUD {garud.version}")

    elif command == "help":
        print("""
Available Commands
------------------
hello
version
help
time
date
system
exit
""")

    elif command == "time":
        print("Current Time:", datetime.now().strftime("%H:%M:%S"))

    elif command == "date":
        print("Today's Date:", datetime.now().strftime("%d-%m-%Y"))

    elif command == "system":
        print("Operating System:", platform.system())
        print("Release:", platform.release())

    elif command == "exit":
        print("Garud: Goodbye!")
        return False

    else:
        print("Garud: Sorry, I don't understand that command.")

    return True