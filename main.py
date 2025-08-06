import os
from telebot import TeleBot, types

# توکن را از متغیر محیطی بگیر
TOKEN = os.environ['BOT_TOKEN']
bot = TeleBot(TOKEN)

# پیام خوش‌آمدگویی
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "خوش آمدی! 📚\nاسم یک کتاب یا کلمه 'pdf' را بنویس تا برات پیدا کنم.")

# پاسخ به همه پیام‌ها
@bot.message_handler(func=lambda m: True)
def echo_all(message):
    text = message.text.lower()

    if 'کتاب' in text or 'pdf' in text:
        bot.reply_to(message, "در حال جستجو برای فایل مورد نظر... 🔍 (نمونه)")
        # اینجا می‌تونی به جستجو در کانال‌ها یا دیتابیس وصل شوی
    else:
        bot.reply_to(message, "پیام‌ات را دریافت کردم! 📩")

# اجرای ربات
bot.infinity_polling()
