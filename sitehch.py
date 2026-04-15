import requests

site = input("enter site URL: ")

def checksite(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            print(f"{url} is reported healthy!")
        else:
            print(f"{url} returned status: {response.status_code}")
    except Exception as e:
        print(f"Could not reach {url}: {e}")

checksite(site)
