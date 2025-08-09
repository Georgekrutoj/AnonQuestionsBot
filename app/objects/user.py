class User:
    def __init__(
            self,
            *,
            telegram_id: int,
            full_name: str,
            link: str
    ) -> None:
        self.__telegram_id = telegram_id
        self.__full_name = full_name
        self.__link = link

    def __call__(self) -> tuple[int, str, str]:
        return self.telegram_id, self.full_name, self.link

    @property
    def telegram_id(self) -> int:
        return self.__telegram_id

    @property
    def full_name(self) -> str:
        return self.__full_name

    @property
    def link(self) -> str:
        return self.__link

    @link.setter
    def link(
            self,
            new_link: str
    ) -> None:
        self.__link = new_link
