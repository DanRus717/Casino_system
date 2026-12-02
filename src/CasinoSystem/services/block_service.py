from src.CasinoSystem.repositories import bank_accounts_repository, user_repository


def block(user_id): #перенос денег на счет казино, удаление счета, блокировка пользователя. Проверки: существование разблокирован не админ
    if user_id == 1:
        raise Exception("Нельзя заблокировать администратора.")
    if user_repository.get_by_id(user_id) is not None:
        if user_repository.get_by_id(user_id).user_role != 3:
            user = user_repository.get_by_id(user_id)
            bank = bank_accounts_repository.get_by_id(user.bank_id)
            casino = bank_accounts_repository.get_by_id(1)

            bank_accounts_repository.update(1,casino.money+bank.money,casino.profit+bank.money)

            user_repository.remove_bank(user_id)

            bank_accounts_repository.delete_account(bank.account_id)

            user_repository.block(user_id)
            return None
        else: raise Exception("Пользователь уже заблокирован.")
    else: raise Exception("Пользователя не существует.")