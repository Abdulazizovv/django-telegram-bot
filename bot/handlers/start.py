from telebot import types
from bot.loader import bot
from botapp.models import BotUser


@bot.message_handler(commmands=["start"])
def start_handler(message: types.Message):

    user, created = BotUser.objects.get_or_create(
        user_id=message.from_user.id,
        defaults={
            "username": message.from_user.username,
            "full_name": message.from_user.full_name
        }
    )

    bot.send_message(
        chat_id=message.chat.id,
        text="Assalomu alaykum! Botimizga xush kelibsiz!"
    )
