import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)

PIPE  = "│   "
TEE   = "├── "
LAST  = "└── "
BLANK = "    "


def visualize_tree(directory: Path, prefix: str = "") -> None:
    entries = sorted(directory.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))

    for index, entry in enumerate(entries):
        is_last = index == len(entries) - 1
        connector = LAST if is_last else TEE

        if entry.is_dir():
            print(f"{prefix}{connector}{Fore.BLUE}{Style.BRIGHT}{entry.name}/")
            extension = BLANK if is_last else PIPE
            visualize_tree(entry, prefix + extension)
        else:
            print(f"{prefix}{connector}{Fore.GREEN}{entry.name}")


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()

    if not path.exists():
        print(f"{Fore.RED}Помилка: шлях '{path}' не існує.")
        sys.exit(1)

    if not path.is_dir():
        print(f"{Fore.RED}Помилка: '{path}' не є директорією.")
        sys.exit(1)

    print(f"{Fore.BLUE}{Style.BRIGHT}{path.resolve()}/")
    visualize_tree(path)


if __name__ == "__main__":
    main()