from telebot import TeleBot
from environs import Env

env = Env()
env.read_env()

BOT_TOKEN = env.str("BOT_TOKEN", None)

if not BOT_TOKEN:
    raise ValueError("Bot token sozlanmagan!")

bot = TeleBot(token=BOT_TOKEN, parse_mode="HTML")
