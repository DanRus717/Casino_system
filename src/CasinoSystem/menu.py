from src.CasinoSystem.services import block_service
from src.CasinoSystem.services.check_service import check_users,check_operations,check_accounts
from src.CasinoSystem.services.export_service import export_users
from src.CasinoSystem.services.game_service import game
from src.CasinoSystem.services.money_service import deposit_money, withdraw_money, check_money
from src.CasinoSystem.services.role_service import role_name
from src.CasinoSystem.services.user_operations_service import check_user_operations


# -------------------------
# ADMIN MENU
# -------------------------
def admin_menu(user):

    while True:

        print(f"\n===== Администратор ({user.login}) =====")
        print("1. Меню гостей")
        print("2. Меню операций")
        print("3. Меню аккаунтов")
        print("4. Экспортировать данные пользователей.")
        print("0. Выход")

        choice = input("Выберите действие: ")

        match choice:
            case "1":
                users_menu()
            case "2":
                all_operations_menu()
            case "3":
                all_accounts_menu()
            case "4":
                export_users()
            case "0":
                break
            case _:
                print("Ошибка ввода")

# -------------------------
# USERS MENU
# -------------------------
def users_menu():

    while True:

        print("\n===== Пользователи =====")
        print("1. Заблокировать пользователя")
        #print("2. Удалить пользователя")
        print("2. Посмотреть список пользователей")
        print("3. Посмотреть операции пользователя")
        print("0. Назад")

        choice = input("Выберите действие: ")

        match choice:
            case "1":
                block_menu()
            #case "2":
            #    break
            case "2":
                check_menu()
            case "3":
                oper_check_menu()
            case "0":
                break
            case _:
                print("Ошибка ввода.")



# -------------------------
# BLOCK
# -------------------------
def block_menu():

    while True:

        print("\n===== Блокировка =====")

        users = check_users()

        if len(users)==1:
            print("Существует только админ.")
            break
        for u in users:
            if u.user_role != 3:
                full_name = f"{u.surname} {u.name} {u.patronymic or ''}"
                print(f"{u.user_id}. {full_name} - {role_name(u.user_role)}")
        choice=int(input("Выберите пользователя для блокировки (нажмите 0 для выхода): "))

        if choice == 0:
            break

        try:
            block_service.block(choice)
            print("Успешно.")
        except Exception as e:
            print(f"\nОшибка: {e}")

# -------------------------
# CHECK
# -------------------------
def check_menu():

    while True:

        print("\n===== Просмотр пользователей =====")

        users = check_users()

        if len(users)==1:
            print("Существует только админ.")
            break

        for u in users:
            full_name = f"{u.surname} {u.name} {u.patronymic or ''}"
            print(f"{u.user_id}. {full_name} - {role_name(u.user_role)}. Зарегестрирован: {u.date_of_reg}. Последний раз был: {u.date_last_enter}")

        print("Нажмите любую кнопку, чтобы выйти.")
        choice = input()
        if True:
            break


# -------------------------
# CHECK USER OPERATIONS
# -------------------------
def oper_check_menu():

    while True:

        print("\n===== Выбор пользователя =====")
        users = check_users()

        if len(users)==1:
            print("Существует только админ.")
            break

        for u in users:
            full_name = f"{u.surname} {u.name} {u.patronymic or ''}"
            print(f"{u.user_id}. {full_name} - {role_name(u.user_role)}")

        choice = input("Выберите пользователя кроме админа (напишите 0 для выхода): ")
        match choice:
            case x if x > "1":
                user_operations_menu(x)
            case "0":
                break
            case _:
                print("Ошибка ввода.")

# -------------------------
# USER OPERATIONS
# -------------------------
def user_operations_menu(user_id):

    while True:

        print("\n===== Просмотр операций =====")
        operations = check_user_operations(user_id)

        try:
            if not operations:
                print("Операций нет.")
                break

            for o in operations:
                type = "Deposit" if o.operation_type  else "Withdraw"
                print(f"{o.operation_id}. {type} - {o.amount}")

            print("Нажмите любую кнопку, чтобы выйти.")
            input()
            if True:
                break
        except Exception as e:
            print(f"{e}")

# -------------------------
# ALL OPERATIONS
# -------------------------
def all_operations_menu():

    while True:

        print("\n===== Просмотр операций =====")
        operations = check_operations()

        if not operations:
            print("Операций нет.")
            break

        for o in operations:
            type = "Deposit" if o.operation_type == True else "Withdraw"
            print(f"{o.operation_id}. {o.operation_user} {type} - {o.amount}")

        print("Нажмите любую кнопку, чтобы выйти.")
        choice = input()
        if True:
            break

# -------------------------
# ALL ACCOUNTS
# -------------------------
def all_accounts_menu():

    while True:

        print("\n===== Просмотр аккаунтов =====")
        print("Пример: 1. <деньги> <принесено на счет казино>")
        accounts=check_accounts()
        for a in accounts:
            print(f"{a.account_id}. {a.money} {a.profit}")
        print("Нажмите любую кнопку, чтобы выйти.")
        choice = input()
        if True:
            break

"""
# -------------------------
# DELETE
# -------------------------
def reservations_menu(user):

    while True:

        print("\n===== Бронирования =====")
        print("1. Все")
        print("2. Возврат")
        print("0. Назад")

        choice = input("Выберите: ")

        if choice == "1":

            reservations = get_all_reservations()

            if not reservations:
                print("Нет бронирований")
                continue

            for r in reservations:
                print(f"{r.reservation_id} | Book {r.book_id} | Status {r.status}")

        elif choice == "2":

            reservation_id = input("ID брони: ")

            try:
                return_book(int(reservation_id), user.user_id)
                print("Возвращено")
            except Exception as e:
                print(e)

        elif choice == "0":
            break
"""
# -------------------------
# PLAYER MENU
# -------------------------
def player_menu(user):

    while True:

        print(f"\n===== Игрок ({user.login}) =====")
        print("1. ИГРАТЬ!")
        print("2. Операции по счету")
        print("0. Выход")

        choice = input("Выберите действие: ")

        match choice:
            case "1":
                game_menu(user)
            case "2":
                bank_operations_menu(user)
            case "0":
                break
            case _:
                print("Ошибка ввода.")
# -------------------------
# GAME MENU
# -------------------------
def game_menu(user):
    print(f"\n===== ИГРА =====")
    bet = int(input("Введите ставку (или 0 для выхода): "))
    try:
        print(game(bet, user.user_id))
    except Exception as e:
        print(f"{e}")


# -------------------------
# BANK OPERATIONS MENU
# -------------------------
def bank_operations_menu(user):

    while True:

        print(f"\n===== Пополнение и снятие со счета =====")
        print("1. Пополнить")
        print("2. Снять")
        print("0. Выход")
        print(f"Денег на счете: {check_money(user.user_id)}")

        choice = input("Выберите действие: ")

        match choice:
            case "1":
                try:
                    money = int(input("Введите сумму пополнения:"))
                    deposit_money(money, user.user_id)
                except Exception as e:
                    print(f"{e}")
            case "2":
                try:
                    money = int(input("Введите сумму снятия:"))
                    withdraw_money(money,user.user_id)
                    print("Успешно.")
                except Exception as e:
                    print(f"{e}")
            case "0":
                break
            case _:
                print("Ошибка ввода.")