import requests

API_KEY = "72a48bf1dc3b50fd66784f7418eab1f4"
BASE_URL = f"https://superheroapi.com/api/{API_KEY}"

hero_name = input("Insert a superhero or supervillain name: ")

search_url = f"{BASE_URL}/search/{hero_name}"

response = requests.get(search_url)

if response.status_code == 200:
    data = response.json()
    results = data.get("results", [])

    if results:
        for hero in results:
            print("Name:", hero["name"])
            print("Full Name:", hero["biography"]["full-name"])
            print("Publisher:", hero["biography"]["publisher"])
            print("First Appearance:", hero["biography"]["first-appearance"])
            print("Powerstats:")
            for stat, value in hero["powerstats"].items():
                print(f"  {stat.capitalize()}: {value}")
            print("-" * 40)
    else:
        print("Couldnt find the name.")
else:
    print("An error occurred:", response.status_code)