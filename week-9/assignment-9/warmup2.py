import requests

def fetch_age_data(name):
    url = "https://api.agify.io/"
    params = {"name": name}

    try: 
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e: 
        print(f"Error fetching data: {e}")
        return None    

    cleaned = {
        "name": data["name"],
        "age": data["age"],
        "birthday": data.get("birthday", "Not available"),
    }
    return cleaned

def print_summary(person):
    print(f"Name: {person['name']}")
    print(f"Predicted age: {person['age']}")
    print(f"Birthday: {person['birthday']}")


if __name__ == "__main__":
    person = fetch_age_data("michael")
    if person:
        print_summary(person)