import requests
from time import sleep


def login():
    try:
        response = requests.get("https://hotspot.vodafone.de/api/v4/session")
        json = response.json()
        session = json.get("session")
        url = f"https://hotspot.vodafone.de/api/v4/login?loginProfile=6&accessType=termsOnly&sessionID={session}&action=redirect&portal=bayern"
        requests.get(url)

    except Exception as exception:
        print(exception)


def main(delay: int = 60):
    while True:
        login()
        sleep(delay)


if __name__ == "__main__":
    main()
