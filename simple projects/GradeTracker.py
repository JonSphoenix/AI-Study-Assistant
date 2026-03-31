

#take the sudent name and grades for 3 subjects and shows whether the student is passing or failing 
#shows student with their average grade 
#shows who is passing, who is failing(passing grade = 50%)
#saves and loads from json 

import json

data = []


class Students:
    
    
    def __init__(self, name, math, english, science):
        self.name = name
        self.math = math
        self.english = english
        self.science = science
        data.append({'Name': name, 'Math': math, 'English': english, 'Science': science})
        
    def avg(self):
        return (self.math + self.english + self.science) / 3

    def display(self):
        average = self.avg()
        status = 'PASSED' if average >= 50 else 'FAILED'
        print(f'Name: {self.name} | Math: {self.math} English: {self.english} Science: {self.science} | Average: {average:.1f} | {status}')
        
def save_data():
    with open('studentdata.json', 'w') as f:
        json.dump(data, f)
    print('Saved!')
    
def load_data():
    global data
    try:
        with open ('studentdata.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []
        
    
load_data()
data.clear()
student = Students('Raja3', 60, 60, 60)
student2 = Students('raja2', 50, 40, 40)
student.display()
student2.display()
print(data)
save_data()
