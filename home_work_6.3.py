import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)

def print_tree(directory: Path, prefix: str = ""):

    try:
        items = list(directory.iterdir())
        items.sort(key=lambda x: (not x.is_dir(), x.name.lower()))
    except PermissionError:
        print(f"{prefix}🛑 Немає доступу до папки {directory.name}")
        return

    total_items = len(items)
    
    for index, item in enumerate(items):
        is_last = (index == total_items - 1)
        
        connector = "┗ " if is_last else "┣ "
        
        if item.is_dir():

            print(f"{prefix}{connector}{Fore.BLUE}📂 {item.name}{Style.RESET_ALL}")
            
            new_prefix = prefix + ("  " if is_last else "┃ ")
            
            print_tree(item, new_prefix)
        else:
            print(f"{prefix}{connector}{Fore.GREEN}📜 {item.name}{Style.RESET_ALL}")

def main():
    if len(sys.argv) < 2:
        print(Fore.RED + "Помилка: Будь ласка, вкажіть шлях до директорії як аргумент.")
        print(Fore.YELLOW + "Приклад: python home_work_6.3.py /шлях/до/папки")
        return

    path_str = sys.argv[1]
    path = Path(path_str)

    if not path.exists():
        print(Fore.RED + f"Помилка: Шлях '{path_str}' не існує.")
        return
    
    if not path.is_dir():
        print(Fore.RED + f"Помилка: Шлях '{path_str}' не є директорією.")
        return

    print(f"{Fore.YELLOW}📦 {path.name}/")
    
    print_tree(path)

if __name__ == "__main__":
    main()