import os
import requests

API_Key = os.environ.get('RESTCOUNTRIES_API_KEY')

if not API_Key:
    print('No API key found. Set RESTCOUNTRIES_API_KEY and try again.')
    exit()

url = 'https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population'

headers = {'Authorization': f'Bearer {API_Key}'}

try:
    response = requests.get(url, headers=headers, timeout=15)

    if response.status_code != 200:
        print('Error: Counldn\'t retrieve country data')
        exit()

    data = response.json()

except requests.exceptions.RequestException:
    print('Error: Could\'t reach the server. Check connection.')
    exit()

try:
    raw_countries = data['data']['objects']
except (KeyError, TypeError):
    print('Error: Unknown API response format.')

countries = []

for item in raw_countries:

    names = item.get('names', {})
    name = names.get('common', names.get('official', 'Unknown'))

    capital_list = item.get('capitals', [])

    if capital_list:
        capital = capital_list[0].get('name', 'None')
    else:
        capital = 'None'

    region = item.get('region', 'Unknown')
    population = item.get('population', 0)

    country = {
        'name': name,
        'capital': capital,
        'region': region,
        'population': population
    }

    countries.append(country)

def display_country(country):
    print(
        f"{country['name']} - Capital: {country['capital']}"
        f"| Region: {country['region']}"
        f"| Population: {country['population']:,}"
    )

def search_countries(countries):
    search_term = input('Search: ').strip().lower()

    matches = [
        country for country in countries
        if search_term in country['name'].lower()
    ]

    if matches:
        for country in matches:
            display_country(country)
    else:
        print('No countries found.')


def filter_by_region(countries):
    region_name = input('Region: ').strip().lower()

    matches = [
        country for country in countries
        if country['region'].lower() == region_name
    ]

    matches.sort(
        key=lambda country: country['population'],
        reverse=True
    )

    if matches:
        for country in matches:
            display_country(country)
    else:
        print('No countries found for that region.')


while True:
    print('\n=== Country Explorer ===')
    print('1. Search by name')
    print('2. Filter by region')
    print('3. Quit')

    choice = input('Choose an option (1-3): ').strip()

    if choice == '1':
        search_countries(countries)
    elif choice == '2':
        filter_by_region(countries)
    elif choice == '3':
        print('Goodbye!')
        break

    else:
        print('Not an option. Please choose 1,2, or 3.')
