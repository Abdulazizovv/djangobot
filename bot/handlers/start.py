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

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("Telefon raqamni yuborish📞", request_contact=True)
    markup.add(btn1)

    if not user.phone_number:
        bot.send_message(message.chat.id, "Assalomu alaykum. Ro'yxatdan o'tish"\
                         "uchun telefon raqamingizni pastdagi tugma orqali yuboring👇",
                         reply_markup=markup)
        return
    
    bot.send_message(message.chat.id, "Siz allaqachon ro'yxatdan o'tgansiz")



@bot.message_handler(content_types=["contact"])
def handle_contact(message: types.Message):
    bot_user = BotUser.objects.filter(user_id=message.from_user.id).first()
    if not bot_user:
        bot.send_message(message.from_user.id, "Avval /start bosing")
        return
    phone_number = message.contact.phone_number
    if not phone_number.startswith("+"):
        phone_number = "+" + phone_number

    bot_user.phone_number = phone_number
    bot_user.save()
    bot.send_message(message.from_user.id, "Ro'yxatdan o'tdingiz✅")
