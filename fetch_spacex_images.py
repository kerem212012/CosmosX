import requests
from NASA import get_content, get_ext
import argparse


def get_SpaceX_url(url):
    response = requests.get(url)
    response.raise_for_status()
    urls = []
    for i in range(len(response.json()['links']['flickr']["original"])):
        urls.append(response.json()['links']['flickr']["original"][i])
    return urls


parser = argparse.ArgumentParser()
parser.add_argument("-x", "--spacex", help="enter id")
args = parser.parse_args()

if args.spacex:
    urls = get_SpaceX_url(f"https://api.spacexdata.com/v5/launches/{args.spacex}")
    for i in range(len(urls)):
        url = urls[i]
        with open(f"images/SpaceX_{i + 1}{get_ext(url)}", "wb") as file:
            file.write(get_content(url))
else:
    urls = get_SpaceX_url("https://api.spacexdata.com/v5/launches/5eb87d46ffd86e000604b388")
    for i in range(len(urls)):
        url = urls[i]
        with open(f"images/SpaceX_{i + 1}{get_ext(url)}", "wb") as file:
            file.write(get_content(url))