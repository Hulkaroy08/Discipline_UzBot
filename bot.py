import telebot
import os
from datetime import datetime

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Salom! Vazifani shu yerga yubor.")

@bot.message_handler(content_types=['text'])
def handle_task(message):
    user = message.from_user.first_name
    time = datetime.now().strftime("%H:%M")
    text = message.text

    bot.reply_to(message, f"✅ {user} vazifa yubordi\n🕒 Vaqt: {time}\n📌 Matn: {text}")

bot.infinity_polling()
