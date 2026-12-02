from src.CasinoSystem.repositories import bank_accounts_repository
from src.CasinoSystem.repositories import user_repository
from random import randint


def game(bet:int, user_id:int):
    user = user_repository.get_by_id(user_id)
    bank = bank_accounts_repository.get_by_id(user.bank_id)
    casino = bank_accounts_repository.get_by_id(1)

    if bet == 0:
        raise Exception("До свидания.")

    if bet < 0:
        raise Exception("Ставка не может быть отрицательной.")

    if bank.money-bet < 0:
        raise Exception("Недостаточно средств.")

    if user.user_role == 3:
        raise Exception("Заблокированный не может играть.")

    if randint(1,100)>70:
        bank_accounts_repository.update(bank.account_id, bank.money+bet, bank.profit-bet)
        bank_accounts_repository.update(1, casino.money-bet, casino.profit-bet)
        return "Win."
    else:
        bank_accounts_repository.update(bank.account_id, bank.money-bet, bank.profit+bet)
        bank_accounts_repository.update(1, casino.money+bet, casino.profit+bet)
        return "Lose. Try again!"