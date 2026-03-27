from django.core.management.base import BaseCommand
from bot.loader import bot



class Command(BaseCommand):
    help = 'Telegram-bot'

    def handle(self, *args, **options):
        pass

print("Bot ishga tushdi")
bot.infinity_polling()