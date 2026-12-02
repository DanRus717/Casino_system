from src.CasinoSystem.models.operations import Operations
from src.CasinoSystem.repositories import operations_repository, user_repository


def check_user_operations(user_id) -> list[Operations]: #Проверки: существование
    if user_repository.get_by_id(user_id) is None:
        return None

    return operations_repository.get_by_operator(user_id)#raise Exception("Пользователя не существует")