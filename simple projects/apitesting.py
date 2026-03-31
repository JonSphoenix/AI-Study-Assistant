import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=33.6&longitude=73.05&current_weather=true"

response = requests.get(url)
data =  response.json()

def show_weather(data):
    temp = data['current_weather']['temperature']
    date = data['current_weather']['time']
    windspeed = data['current_weather']['windspeed']
    
    daynight = 'Daytime' if data['current_weather']['is_day'] == 1 else 'NightTime'    
    
    
    
    
    print('Rawalpindi Weather')
    print(daynight)
    print(f'Temperature : {temp}')
    print(f'Windspeed : {windspeed}')
    print(f'Date :  {date}')
    
    
show_weather(data)