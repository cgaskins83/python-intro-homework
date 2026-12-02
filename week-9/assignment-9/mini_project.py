import os
import requests


def fetch_countries():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("Error: No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return None

    url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"
    headers = {"Authorization": f"Bearer {api_key}"}

    try:
        response = requests.get(url, headers=headers)
    except requests.exceptions.RequestException:
        print("Error: Could not reach the server. Check your connection and try again.")
        return None

    if response.status_code != 200:
        print(f"Error: Request failed with status code {response.status_code}.")
        return None

    raw_countries = response.json()["data"]["objects"]

    cleaned = []
    for item in raw_countries:
        capitals = item.get("capitals")
        if capitals:
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        cleaned.append({
            "name": item.get("names", {}).get("common", "Unknown"),
            "capital": capital,
            "region": item.get("region") or "N/A",
            "population": item.get("population") or 0,
        })

    return cleaned


def search_by_name(countries):
    term = input("Search: ").strip().lower()
    if not term:
        print("Please enter a search term.")
        return

    matches = []
    for c in countries:
        if term in c["name"].lower():
            matches.append(c)

    if not matches:
        print("No matching countries found.")
        return

    for c in matches:
        print(f"{c['name']} — Capital: {c['capital']} | Region: {c['region']} | Population: {c['population']:,}")


def filter_by_region(countries):
    region = input("Region (e.g., Africa, Asia, Europe): ").strip().lower()

    matches = []
    for c in countries:
        if c["region"].lower() == region:
            matches.append(c)

    if not matches:
        print("No countries found for that region.")
        return

    sorted_matches = sorted(matches, key=lambda c: c["population"], reverse=True)

    for c in sorted_matches:
        print(f"{c['name']} — Capital: {c['capital']} | Region: {c['region']} | Population: {c['population']:,}")


countries = fetch_countries()
if not countries:
    exit()

countries = fetch_countries()
if not countries:
    exit()

while True:
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")
    choice = input("Choose an option (1-3): ").strip()

    if choice == "1":
        search_by_name(countries)
    elif choice == "2":
        filter_by_region(countries)
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Please choose 1, 2, or 3.")