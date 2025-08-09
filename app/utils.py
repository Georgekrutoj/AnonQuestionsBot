from random import randint
from random import choice
from random import shuffle

POSSIBLE_SYMBOLS = ("ABCDEFGHIJKLMNOPQRSTUVWXYZ"
                    "abcdefghijklmnopqrstuvwxyz"
                    "0123456789")  # For link generation


def gen_link() -> str:
    length = randint(10, 15)
    link = [choice(POSSIBLE_SYMBOLS) for _ in range(length)]
    shuffle(link)

    return "".join(link)
