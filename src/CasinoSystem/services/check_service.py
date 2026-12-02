from src.CasinoSystem.models.bank_accounts import Bank_accounts
from src.CasinoSystem.models.operations import Operations
from src.CasinoSystem.models.users import Users
from src.CasinoSystem.repositories import user_repository, operations_repository, bank_accounts_repository


def check_users() -> list[Users]:
    return user_repository.get_all()

def check_operations() -> list[Operations]:
    return operations_repository.get_all_operations()

def check_accounts() -> list[Bank_accounts]:
    return bank_accounts_repository.get_all_accounts()