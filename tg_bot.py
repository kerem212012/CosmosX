from environs import Env
import telebot
import requests


env = Env()
env.read_env()


TOKEN = env.str("TOKEN_TG_BOT")
bot = telebot.TeleBot(TOKEN)

def get_NASA_APOD_urls(count):
    params = {"api_key": env.str("API_KEY_NASA"),
              "count": count}
    api_url = f"https://api.nasa.gov/planetary/apod"
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    urls = []
    for i in range(count):
        urls.append(response.json()[i]["url"])
    return urls

def get_image_from_api():
    urls = get_NASA_APOD_urls(3)
    urls_content = []
    for i in range(len(urls)):
        url = urls[i]
        response = requests.get(url)
        response.raise_for_status()
        urls_content.append(response.content)
    return urls_content
def job():
    image_data = get_image_from_api()
    for i in range(len(image_data)):
        bot.send_photo('@cosmospicture', image_data[i])

@bot.message_handler(commands=['publish_photo'])
def publish_photo(message):
    photo = get_image_from_api()
    for i in range(len(photo)):
        bot.send_photo('@cosmospicture', photo[i])

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.reply_to(message, "Привет! Я твой бот.")

@bot.message_handler(commands=['publish_text'])
def publish_text(message):
    bot.send_message('@cosmospicture', 'Привет! Это тестовое сообщение.')

@bot.message_handler(commands=['publish_photo'])
def publish_photo(message):
    with open('images/Earth_1.png', 'rb') as photo:
        bot.send_photo('@cosmospicture', photo)


bot.polling()
