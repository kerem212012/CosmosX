import requests
from os.path import splitext
from urllib.parse import urlsplit
from environs import Env


env = Env()
env.read_env()


def get_NASA_urls():
    params = {"api_key": env.str("API_KEY_NASA"),
              "count": 5}
    api_url = f"https://api.nasa.gov/planetary/apod"
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    urls = []
    for i in range(5):
        urls.append(response.json()[i]["url"])
    return urls


def get_content(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.content


def get_ext(image_url):
    return splitext(urlsplit(image_url).path)[1]


if __name__ == '__main__':
    try:
        urls = get_NASA_urls()
        for i in range(len(urls)):
            url = urls[i]
            with open(f"images/NASA_{i + 1}{get_ext(url)}", "wb") as file:
                file.write(get_content(url))
    except ConnectionError:
        print("Check your internet")
