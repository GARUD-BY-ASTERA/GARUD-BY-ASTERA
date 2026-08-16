from core.garud import Garud
from modules.commands import execute


def main():
    garud = Garud()
    garud.start()

    running = True

    while running:
        command = input("You: ")
        running = execute(command, garud)


if __name__ == "__main__":
    main()