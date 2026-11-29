from environs import Env
import requests
import schedule
import telebot
import time


env = Env()
env.read_env()

TOKEN = env.str("TOKEN_TG_BOT")
bot = telebot.TeleBot(TOKEN)

def get_NASA_APOD_urls():
    params = {"api_key": env.str("API_KEY_NASA"),
              "count":1}
    api_url = f"https://api.nasa.gov/planetary/apod"
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    return response.json()[0]["url"]

def get_image_from_api():
    urls = get_NASA_APOD_urls()
    urls_content = []
    url = urls
    response = requests.get(url)
    response.raise_for_status()
    urls_content.append(response.content)
    return urls_content[0]

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.reply_to(message, "Привет! Я твой бот.")

def job():
    image_data = get_image_from_api()
    bot.send_photo('@cosmospicture', image_data)
def job2():
    with open('images/Earth_1.png', 'rb') as photo:
        bot.send_photo('@cosmospicture', photo)

schedule.every().day.at("12:00").do(job2)
schedule.every().day.at("12:00").do(job2)
schedule.every().day.at("12:00").do(job)

while True:
    schedule.run_pending()
    time.sleep(1)