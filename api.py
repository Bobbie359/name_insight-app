import requests

def get_age(name):
    url = f"https://api.agify.io/?name={name}"
    response = requests.get(url)


    if response.status_code != 200:
        return None

    return response.json()