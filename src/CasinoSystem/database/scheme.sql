DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS user_roles;
DROP TABLE IF EXISTS operations;
DROP TABLE IF EXISTS bank_accounts;

CREATE TABLE user_roles(
    user_role_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE bank_accounts(
    account_id INTEGER PRIMARY KEY AUTOINCREMENT,
    money INTEGER NOT NULL,
    profit INTEGER NOT NULL
);

CREATE TABLE users(
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_role INTEGER NOT NULL,
    bank_id INTEGER,
    name TEXT NOT NULL,
    surname TEXT NOT NULL,
    patronymic TEXT,
    login TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    date_of_reg DATE NOT NULL,
    date_last_enter DATE NOT NULL,
    FOREIGN KEY (user_role) REFERENCES user_roles(user_role_id),
    FOREIGN KEY (bank_id) REFERENCES bank_accounts(account_id)
);

CREATE TABLE operations(
    operation_id INTEGER PRIMARY KEY AUTOINCREMENT,
    operation_type BIT,
    user_operator INTEGER NOT NULL,
    amount INTEGER NOT NULL,
    FOREIGN KEY (user_operator) REFERENCES users(user_id)
);

INSERT INTO user_roles (name)
VALUES ('Admin'), ('Player'), ('Blocked');




