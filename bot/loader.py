from telebot import TeleBot
from environs import Env

env = Env()
env.read_env()

TOKEN = env.str("TOKEN", None)
ADMINS = env.list("ADMINS", [])

bot = TeleBot(token=TOKEN)

# agar token sozlanmagan bo'lsa kodni to'xtatish
if not TOKEN:
    raise Exception("Token is not set. Please add token to .env")

def notify_admin():
    """Adminlarni ogohlantirish"""
    from time import sleep
    if ADMINS:
        for admin in ADMINS:
            sleep(0.3)
            try:
                bot.send_message(admin, "Men ishga tushdim")
            except:
                pass



