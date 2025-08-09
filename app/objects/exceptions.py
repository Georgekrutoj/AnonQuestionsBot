class UserExistenceException(Exception):
    def __init__(
            self,
            message: str = "this user already exists",
            /
    ) -> None:
        super().__init__(message)


class LinkExistenceException(Exception):
    def __init__(
            self,
            message: str = "this link already exists",
            /
    ) -> None:
        super().__init__(message)
