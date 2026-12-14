import requests

url = 'https://api.agify.io/?name=michael'

response = requests.get(url)

data = response.json()

print('Name:', data['name'])
print('predicted age:', data['age'])

birthday = data.get('birthday', 'Not available')
print('Birthday:', birthday)