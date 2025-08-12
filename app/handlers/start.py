import re

from aiogram import Router
from aiogram import F
from aiogram import types
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.filters import CommandObject
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder

from ..configs import START_URL
from ..configs import SHARE_URL
from ..configs import LINK_GETTING_TEXT
from ..utils import gen_link

from ..objects import User
from ..objects import UsersDB
from ..objects import UserExistenceException
from ..objects import LinkExistenceException

from ..states import MessageExchange

router = Router()


@router.message(CommandStart(
    deep_link=True,
    magic=F.args.regexp(re.compile(r"[A-Za-z0-9]{10,15}"))
))
async def start_with_link(
        message: types.Message,
        command: CommandObject,
        state: FSMContext,
        db: UsersDB
) -> None:
    link = command.args.split("=")[0]
    to_user = db.get_user_by_link(link)
    from_user__id = message.from_user.id

    if from_user__id == to_user.telegram_id:
        await message.answer("Нельзя отправлять сообщения самому себе!")
        return

    await state.update_data(from_user_id=from_user__id, to_user_id=to_user.telegram_id)
    await message.answer(
        text=f"Отправьте сообщение пользователю <b>{to_user.full_name}</b>!",
        parse_mode=ParseMode.HTML
    )
    await state.set_state(MessageExchange.waiting_for_question)


@router.message(CommandStart())
async def start(
        message: types.Message,
        db: UsersDB
) -> None:
    try:
        user = User(
            telegram_id=message.from_user.id,
            full_name=message.from_user.full_name,
            link=gen_link()
        )
        db.add_user(user)
        link = START_URL + user.link

        await message.answer(f"Привет, {message.from_user.first_name}!")
    except UserExistenceException:
        link = START_URL + db.get_user_link(message.from_user.id)
    except LinkExistenceException:
        await message.answer("Ой! Что-то пошло не так.\nПопробуйте перезапустить бота (/start).")
        return

    builder = InlineKeyboardBuilder()
    builder.add(types.InlineKeyboardButton(
        text="Поделиться ссылкой",
        url=SHARE_URL.format(link)
    ))

    await message.answer(
        text=LINK_GETTING_TEXT.format(link),
        parse_mode=ParseMode.HTML,
        reply_markup=builder.as_markup()
    )
