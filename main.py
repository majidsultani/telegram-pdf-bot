import telebot

TOKEN ='476013444be816af7cdfd670751c1f4d'

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام به ربات مطالعه‌گران خوش آمدی! چی فایل PDF نیاز داری؟")

@bot.message_handler(func=lambda m: True)
def echo_all(message):
    if "pdf" in message.text.lower() or "کتاب" in message.text:
        bot.reply_to(message, "لطفاً اسم دقیق فایل یا کتاب را بنویسید تا جستجو کنم.")
    else:
        bot.reply_to(message, "درخواست تان ثبت شد. لطفاً چند لحظه منتظر بمانید.")

bot.infinity_polling()
