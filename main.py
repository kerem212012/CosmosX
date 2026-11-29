import requests
from os.path import splitext
from urllib.parse import urlsplit
from environs import Env

env = Env()
env.read_env()


def get_SpaceX_url():
    api_url = "https://api.spacexdata.com/v5/launches/5eb87d46ffd86e000604b388"
    response = requests.get(api_url)
    response.raise_for_status()
    urls = []
    for i in range(len(response.json()['links']['flickr']["original"])):
        urls.append(response.json()['links']['flickr']["original"][i])
    return urls



def fetch_spacex_last_launch(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.content


def get_ext(image_url):
    return splitext(urlsplit(image_url).path)[1]

if __name__ == '__main__':
    try:
        urls = get_SpaceX_url()
        for i in range(len(urls)):
            url = urls[i]
            with open(f"images/SpaceX_{i + 1}{get_ext(url)}", "wb") as file:
                file.write(fetch_spacex_last_launch(url))
    except ConnectionError:
        print("Check your internet")
