import requests
import json

url = 'https://api.exchangerate-api.com/v4/latest/USD'

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
else:
    print(f'error = {response.status_code}')

def converter(data):
    currency = input('which currency? ').upper()
    try:
        rates = data['rates'][currency]
    except KeyError:
        print(f'{currency} is not a valid currency code')
        return
        
    user_input = float(input('How much currency you want to exchange? '))
    output = user_input * rates
    
    print(f'{user_input} USD = {output}{currency}')
    
converter(data)