from aiogram.fsm.state import State
from aiogram.fsm.state import StatesGroup


class MessageExchange(StatesGroup):
    waiting_for_question = State()
    waiting_for_answer = State()
