from django.core.management.base import BaseCommand

from bot.loader import bot

class Command(BaseCommand):
    help = "Telegram botni ishga tushirish"

    def handle(self, *args, **options):
        from bot import handlers
        from bot.loader import BOT_TOKEN
        print(BOT_TOKEN)
        print("#" * 10 + "Bot ishga tushdi" + "#" * 10)
        bot.infinity_polling()