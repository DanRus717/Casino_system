from src.CasinoSystem.database.database import get_connection
from src.CasinoSystem.models.users import Users


def _map(row) -> Users:
    return Users(*row)


def create(user_role, name, surname, patronymic, login, password_hash):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
                INSERT INTO users(user_role, name, surname, patronymic, login, password_hash, date_of_reg, date_last_enter)
                VALUES (?, ?, ?, ?, ?, ?, date('now'), date('now'))
                """, (user_role,  name, surname, patronymic, login, password_hash))

    user_id = cur.lastrowid
    bank_id = user_id

    cur.execute("""
                UPDATE users SET bank_id = ?
                WHERE user_id = ?
                """, (bank_id, user_id))

    conn.commit()
    conn.close()


def get_by_login(login: str) -> Users | None:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
                SELECT user_id, user_role, bank_id, name, surname, patronymic, login, password_hash, date_of_reg, date_last_enter
                FROM users
                WHERE login = ?
                """, (login,))

    row = cur.fetchone()
    conn.close()

    return _map(row) if row else None


def get_by_id(user_id: int) -> Users | None:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
                SELECT user_id, user_role, bank_id, name, surname, patronymic, login, password_hash, date_of_reg, date_last_enter
                FROM users
                WHERE user_id = ?
                """, (user_id,))

    row = cur.fetchone()
    conn.close()

    return _map(row) if row else None


def get_all() -> list[Users]:
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
                SELECT user_id, user_role, bank_id, name, surname, patronymic, login, password_hash, date_of_reg, date_last_enter
                FROM users
                ORDER BY surname, name
                """)

    rows = cur.fetchall()
    conn.close()

    return [_map(r) for r in rows]

def update_date(
    user_id: int,
    date_last_enter: str
):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET date_last_enter = date('now')
        WHERE user_id = ?
    """, (date_last_enter, user_id))

    conn.commit()
    conn.close()

def remove_bank(user_id: int):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
                UPDATE users
                SET bank_id = NULL
                WHERE user_id = ?
                """, (user_id,))

    conn.commit()
    conn.close()

def block(user_id: int):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE users
        SET user_role = 3
        WHERE user_id = ?
    """, (user_id,))

    conn.commit()
    conn.close()



def get_all_with_relations():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
                SELECT
                    u.user_id,
                    u.name,
                    u.surname,
                    u.patronymic,
                    u.login,
                    u.password_hash,
                    u.date_of_reg,
                    u.date_last_enter,

                    r.user_role_id AS role_id,
                    r.name AS role_name,

                    b.account_id AS account_id,
                    b.money AS account_money,
                    b.profit AS account_profit

                FROM users u
                         LEFT JOIN user_roles r
                                   ON u.user_role = r.user_role_id
                         LEFT JOIN bank_accounts b
                                   ON u.bank_id = b.account_id
                ORDER BY u.user_id
                """)

    rows = cur.fetchall()
    columns = [column[0] for column in cur.description]
    conn.close()

    users = []

    for row in rows:
        data = dict(zip(columns, row))

        user = {
            key: data[key]
            for key in (
                "user_id", "name", "surname", "patronymic",
                "login", "password_hash",
                "date_of_reg", "date_last_enter"
            )
        }

        user["role"] = None
        if data["role_id"] is not None:
            user["role"] = {
                "user_role_id": data["role_id"],
                "name": data["role_name"]
            }

        user["bank_account"] = None
        if data["account_id"] is not None:
            user["bank_account"] = {
                "account_id": data["account_id"],
                "money": data["account_money"],
                "profit": data["account_profit"]
            }

        users.append(user)

    return users
