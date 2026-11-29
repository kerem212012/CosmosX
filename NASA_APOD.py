import requests
from environs import Env
from NASA import get_content, get_ext , get_NASA_urls
import argparse

env = Env()
env.read_env()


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


parser = argparse.ArgumentParser()
parser.add_argument("-n", "--nasa", help="enter count",type=int)
args = parser.parse_args()


if args.nasa:
    urls = get_NASA_APOD_urls(args.nasa)
    for i in range(len(urls)):
        url = urls[i]
        with open(f"images/NASA_{i + 1}{get_ext(url)}", "wb") as file:
            file.write(get_content(url))
else:
    urls = get_NASA_APOD_urls(5)
    for i in range(len(urls)):
        url = urls[i]
        with open(f"images/NASA_{i + 1}{get_ext(url)}", "wb") as file:
            file.write(get_content(url))