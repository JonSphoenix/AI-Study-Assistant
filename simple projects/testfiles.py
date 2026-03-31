
days = [
    {"name": "Monday",    "goal": "",  "done": False},
    {"name": "Tuesday",   "goal": "",  "done": False},
    {"name": "Wednesday", "goal": "",  "done": False},
]


print(days[1]['name'])

days[2]['goal'] = 'Functions'
print(days[2]['goal'])

days[0]['done'] = True
print(days[0]['done'])