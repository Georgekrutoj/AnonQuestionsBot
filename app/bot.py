import asyncio

from aiogram import Bot
from aiogram import Dispatcher
from aiogram import F
from aiogram import types
from aiogram.enums import ParseMode
from aiogram.fsm.context import FSMContext

from . import handlers
from .configs import BOT_TOKEN
from .states import QuestionSending

bot = Bot(BOT_TOKEN)
dp = Dispatcher()

dp.include_routers(handlers.start.router)


async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


@dp.message(QuestionSending.waiting_for_text, F.text)
async def send_question(
        message: types.Message,
        state: FSMContext
) -> None:
    data = await state.get_data()
    to_user_id = data["to_user_id"]
    text = message.text

    await bot.send_message(
        chat_id=to_user_id,
        text=f"Вам пришло анонимное сообщение:\n\n<i>{text}</i>",
        parse_mode=ParseMode.HTML
    )
    await message.answer("Сообщение успешно отправлено!")
    await state.clear()

if __name__ == "__main__":
    print("The bot has been successfully started!")
    asyncio.run(main())
