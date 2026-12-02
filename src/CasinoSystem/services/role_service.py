from src.CasinoSystem.repositories.role_repository import get_by_id

def role_name(user_role):
    return get_by_id(user_role).name