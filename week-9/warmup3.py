import os
import requests

API_Key = os.environ.get('RESTCOUNTRIES_API_KEY')

if not API_Key:
    print('No API key found.')
    exit()

url = 'https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population'

headers = {'Authorization': f'Bearer {API_Key}'}

response = requests.get(url, headers=headers)

data = response.json()

countries = data['data']['objects']

for country in countries[:10]:
    print(country['names']['common'])