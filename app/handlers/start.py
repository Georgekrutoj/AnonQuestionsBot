import re

from aiogram import Router
from aiogram import F
from aiogram import types
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.filters import CommandObject
from aiogram.fsm.context import FSMContext

from ..configs import START_URL
from ..configs import LINK_GETTING_TEXT
from ..utils import gen_link

from ..objects import User
from ..objects import UsersDB
from ..objects import UserExistenceException
from ..objects import LinkExistenceException

from ..states import QuestionSending

router = Router()


@router.message(CommandStart(
    deep_link=True,
    magic=F.args.regexp(re.compile(r"[A-Za-z0-9]{10,15}"))
))
async def start_with_link(
        message: types.Message,
        command: CommandObject,
        state: FSMContext
) -> None:
    db = UsersDB()
    link = command.args.split("=")[0]
    to_user = db.get_user_by_link(link)

    await message.answer(
        text=f"Отправьте сообщение пользователю <b>{to_user.full_name}</b>!",
        parse_mode=ParseMode.HTML
    )
    await state.update_data(to_user_id=to_user.telegram_id)
    await state.set_state(QuestionSending.waiting_for_text)


@router.message(CommandStart())
async def start(message: types.Message) -> None:
    db = UsersDB()
    user = User(
        telegram_id=message.from_user.id,
        full_name=message.from_user.full_name,
        link=gen_link()
    )

    try:
        db.add_user(user)

        await message.answer(f"Привет, {message.from_user.first_name}!")
        await message.answer(
            text=LINK_GETTING_TEXT.format(START_URL + user.link),
            parse_mode=ParseMode.HTML
        )
    except UserExistenceException:
        await message.answer(
            text=LINK_GETTING_TEXT.format(START_URL + db.get_user_link(message.from_user.id)),
            parse_mode=ParseMode.HTML
        )
    except LinkExistenceException:
        await message.answer("Ой! Что-то пошло не так.\nПопробуйте перезапустить бота (/start).")
