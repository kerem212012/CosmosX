from environs import Env
import telebot
import schedule
import time

env = Env()
env.read_env()

TOKEN = env.str("TOKEN_TG_BOT")
bot = telebot.TeleBot(TOKEN)

def job2():
    with open('images/Earth_1.png', 'rb') as photo:
        bot.send_photo('@cosmospicture', photo)

schedule.every().day.at("12:00").do(job2)
schedule.every().day.at("12:00").do(job2)

while True:
    schedule.run_pending()
    time.sleep(1)