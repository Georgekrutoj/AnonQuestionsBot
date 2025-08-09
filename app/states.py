from aiogram.fsm.state import State
from aiogram.fsm.state import StatesGroup


class QuestionSending(StatesGroup):
    waiting_for_text = State()
