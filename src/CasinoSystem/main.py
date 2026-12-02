from src.CasinoSystem.database.database import init_db

from src.CasinoSystem.auth import (
    login,
    register
)

from src.CasinoSystem.menu import admin_menu, player_menu

from src.CasinoSystem.services.auth_service import create_default_admin


def main():
    init_db()
    create_default_admin()

    while True:
        print("\n===== Казино =====")
        print("1. Вход")
        print("2. Регистрация игрока")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            user = login()

            if not user:
                continue

            if user.user_role == 1:
                admin_menu(user)
            else:
                player_menu(user)

        elif choice == "2":
            register()

        elif choice == "0":
            print("До свидания!")
            break

        else:
            print("Неверный выбор")


if __name__ == "__main__":
    main()