from telebot import types
from bot.loader import bot
from botapp.models import BotUser


@bot.message_handler(commands=["start"])
def start_handler(message: types.Message):
    user, created = BotUser.objects.update_or_create(
        defaults={
            "full_name": message.from_user.full_name,
            "username": message.from_user.username,
        },
        user_id=message.from_user.id
    )

    if created:
        bot.send_message(message.from_user.id, "Assalomu alaykum xush kelibsiz")
    else:
        bot.send_message(message.from_user.id, "Yana sizmi?")