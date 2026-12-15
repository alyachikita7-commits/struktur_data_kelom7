from menu.menu_utama import MenuUtama


def main():
    menu = MenuUtama()
    try:
        menu.jalankan()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")


if __name__ == "__main__":
    main()
