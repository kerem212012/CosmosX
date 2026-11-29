import requests
from environs import Env
from datetime import date

env = Env()
env.read_env()


def get_image_name(date):
    params = {"api_key": env.str("API_KEY_NASA")}
    api_url = f"https://api.nasa.gov/EPIC/api/natural/date/{date}"
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    image_names = []
    for i in range(10):
        image_names.append(response.json()[i]["image"])
    return image_names


def get_earth_image(date, image_name):
    params = {"api_key": env.str("API_KEY_NASA")}
    api_url = f"https://api.nasa.gov/EPIC/archive/natural/{date.year}/0{date.month}/{date.day}/png/{image_name}.png"
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    return response.content


if __name__ == '__main__':
    try:
        names = get_image_name(date.fromisoformat('2019-05-30'))
        for i in range(len(names)):
            with open(f"images/Earth_{i + 1}.png", "wb") as file:
                file.write(get_earth_image(date.fromisoformat('2019-05-30'), names[i]))
    except ConnectionError:
        print("Check your internet")
