import json

my_data = { 
           'name': 'raja', 'goals':['python', 'AI', 'get job']
           }

with open ('test.json', 'w') as f:
    json.dump(my_data, f )
    
print('Saved!')

with open ('test.json', 'r') as f:
    loaded = json.load(f)
    
print(loaded)
print(loaded['name'])