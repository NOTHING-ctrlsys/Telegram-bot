main.py
import telebot
import os

TOKEN = os.getenv("7990601889:AAEYq-y6_XyROSJN1fBxISguaA7LpyZSRF8")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot is running on Heroku 24/7! 😎")

bot.infinity_polling()
