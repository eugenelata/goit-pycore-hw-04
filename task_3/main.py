import sys
from pathlib import Path
from colorama import init, Fore

init(autoreset=True)


def print_tree(directory: Path, prefix: str = ""):
    items = sorted(directory.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    total = len(items)

    for index, item in enumerate(items):
        connector = "└── " if index == total - 1 else "├── "

        if item.is_dir():
            print(prefix + connector + Fore.BLUE + item.name)
            extension = "    " if index == total - 1 else "│   "
            print_tree(item, prefix + extension)
        else:
            print(prefix + connector + Fore.GREEN + item.name)


def main():
    if len(sys.argv) != 2:
        print(Fore.RED + "Передайте шлях до директорії.")
        sys.exit(1)

    path = Path(sys.argv[1])

    if not path.exists():
        print(Fore.RED + "Шлях не існує.")
        sys.exit(1)

    if not path.is_dir():
        print(Fore.RED + "Це не директорія.")
        sys.exit(1)

    print(Fore.YELLOW + path.name)
    print_tree(path)


if __name__ == "__main__":
    main()