import requests
from environs import Env
from datetime import date
import argparse

env = Env()
env.read_env()


def get_image_name(data):
    params = {"api_key": env.str("API_KEY_NASA")}
    api_url = f"https://api.nasa.gov/EPIC/api/natural/date/{data}"
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    image_names = []
    for i in range(10):
        image_names.append(response.json()[i]["image"])
    return image_names


def get_earth_image(data, image_name):
    params = {"api_key": env.str("API_KEY_NASA")}
    if data.month < 10:
        api_url = f"https://api.nasa.gov/EPIC/archive/natural/{data.year}/0{data.month}/{data.day}/png/{image_name}.png"
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        return response.content
    elif data.month < 10 and data.day < 10:
        api_url = f"https://api.nasa.gov/EPIC/archive/natural/{data.year}/0{data.month}/0{data.day}/png/{image_name}.png"
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        return response.content
    elif data.day < 10:
        api_url = f"https://api.nasa.gov/EPIC/archive/natural/{data.year}/{data.month}/0{data.day}/png/{image_name}.png"
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        return response.content
    else:
        api_url = f"https://api.nasa.gov/EPIC/archive/natural/{data.year}/{data.month}/{data.day}/png/{image_name}.png"
        response = requests.get(api_url, params=params)
        response.raise_for_status()
        return response.content


parser = argparse.ArgumentParser()
parser.add_argument("-e", "--earth", help="enter data")
args = parser.parse_args()

if args.earth:
    names = get_image_name(date.fromisoformat(args.earth))
    for i in range(len(names)):
        with open(f"images/Earth_{i + 1}.png", "wb") as file:
            file.write(get_earth_image(date.fromisoformat(args.earth), names[i]))
else:
    names = get_image_name(date.fromisoformat('2019-05-30'))
    for i in range(len(names)):
        with open(f"images/Earth_{i + 1}.png", "wb") as file:
            file.write(get_earth_image(date.fromisoformat('2019-05-30'), names[i]))