from dotenv import load_dotenv
from os import getenv

load_dotenv(".env")

BOT_TOKEN = getenv("BOT_TOKEN")
START_URL = "t.me/an0n_qu3stions_bot?start="
SHARE_URL = ("t.me/share/url?url="
             "По этой ссылке можно задать мне **анонимный вопрос**:\n\n"
             "👉 {}")
DB_PATH = "app\\data\\users.db"
LINK_GETTING_TEXT = ("Вот твоя персональная ссылка:\n\n"
                     "👉 {}\n\n"
                     "Размести её на видном месте — чтобы тебе могли отправлять вопросы.")
