import sqlite3

from ..configs import DB_PATH

from .user import User
from .exceptions import UserExistenceException
from .exceptions import LinkExistenceException


class UsersDB:
    def __init__(
            self,
            path: str = DB_PATH
    ) -> None:
        self.__connection = sqlite3.connect(path)
        self.__cursor = self.__connection.cursor()

        self.__cursor.execute("""
        CREATE TABLE IF NOT EXISTS Users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER NOT NULL,
            full_name STRING NOT NULL,
            link STRING NOT NULL
        )
        """)
        self.__connection.commit()

    def add_user(
            self,
            user: User
    ) -> None:
        if self.does_user_exist(user.telegram_id):
            raise UserExistenceException(f"user {user.telegram_id} already exists")
        if self.does_link_exist(user.link):
            raise LinkExistenceException(f"link {user.link} already exists")

        self.__cursor.execute("""
        INSERT INTO Users (
            telegram_id,
            full_name,
            link
        ) VALUES (
            ?,
            ?,
            ?
        )
        """, user())
        self.__connection.commit()

    def get_user_by_link(
            self,
            link: str
    ) -> User:
        if not self.does_link_exist(link):
            raise LinkExistenceException(f"{link} link doesn't exist")

        self.__cursor.execute("""
        SELECT *
        FROM Users
        WHERE link = ?
        """, (link,))
        _, telegram_id, full_name, _ = self.__cursor.fetchone()

        return User(
            telegram_id=telegram_id,
            full_name=full_name,
            link=link
        )

    def get_user_link(
            self,
            telegram_id: int
    ) -> str:
        self.__cursor.execute("""
        SELECT link
        FROM Users
        WHERE telegram_id = ?
        """, (telegram_id,))

        return self.__cursor.fetchone()[0]

    def does_user_exist(
            self,
            telegram_id: int
    ) -> bool:
        self.__cursor.execute("""
        SELECT telegram_id
        FROM Users
        WHERE telegram_id = ?
        """, (telegram_id,))

        return bool(self.__cursor.fetchone())

    def does_link_exist(
            self,
            link: str
    ) -> bool:
        self.__cursor.execute("""
        SELECT link
        FROM Users
        WHERE link = ?
        """, (link,))

        return bool(self.__cursor.fetchone())

    def close(self) -> None:
        self.__connection.close()
