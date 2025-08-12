import asyncio

from aiogram import Bot
from aiogram import Dispatcher
from aiogram import F
from aiogram import types
from aiogram.enums import ParseMode
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder

from . import handlers
from .configs import BOT_TOKEN
from .states import MessageExchange
from .objects import UsersDB

bot = Bot(BOT_TOKEN)
dp = Dispatcher()
db = UsersDB()

dp["db"] = db
dp.include_routers(handlers.start.router)


async def main():
    await bot.delete_webhook(drop_pending_updates=True)

    try:
        await dp.start_polling(bot)
    finally:
        db.close()


@dp.message(MessageExchange.waiting_for_question, F.text)
async def send_message(
        message: types.Message,
        state: FSMContext
) -> None:
    data = await state.get_data()
    to_user_id = data["to_user_id"]
    from_user_id = data["from_user_id"]
    text = message.text
    builder = InlineKeyboardBuilder()
    builder.add(types.InlineKeyboardButton(
        text="Ответить",
        callback_data=str(from_user_id)
    ))

    await bot.send_message(
        chat_id=to_user_id,
        text=f"Вам пришло анонимное сообщение:\n\n<i>{text}</i>",
        parse_mode=ParseMode.HTML,
        reply_markup=builder.as_markup()
    )
    await message.answer("Сообщение успешно отправлено!")
    await state.clear()


@dp.callback_query(F.data.isdigit())
async def wait_answer(
        callback: types.CallbackQuery,
        state: FSMContext
) -> None:
    await callback.message.answer("Жду твоего ответа...")
    await callback.answer()
    await state.update_data(to_user_id=int(callback.data))
    await state.set_state(MessageExchange.waiting_for_answer)


@dp.message(MessageExchange.waiting_for_answer, F.text)
async def send_answer(
        message: types.Message,
        state: FSMContext
) -> None:
    data = await state.get_data()
    to_user_id = data["to_user_id"]

    await bot.send_message(
        chat_id=to_user_id,
        text=f"Тебе ответили:\n\n"
             f"<i>{message.text}</i>",
        parse_mode=ParseMode.HTML
    )
    await state.clear()


if __name__ == "__main__":
    print("The bot has been successfully started!")
    asyncio.run(main())
