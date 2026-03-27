from django.core.management.base import BaseCommand
from bot.loader import bot, notify_admin
from bot import handlers



class Command(BaseCommand):
    help = 'Telegram-bot'

    def handle(self, *args, **options):
        pass

print("Bot ishga tushdi")
notify_admin()
bot.infinity_polling()