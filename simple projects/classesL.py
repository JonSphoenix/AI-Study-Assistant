import json


class ContactBook:
    def __init__(self):
        self.contacts = []
        
    def add(self, name, number):
        self.contacts.append({'Name': name, 'Number':number })
        
    def show(self):
        for index, contact in enumerate(self.contacts):
            print(f'{index + 1}. {contact['Name']} - {contact['Number']}')
            
    def save(self):
        with open('classcontacts.json', 'w') as f:
            json.dump(self.contacts, f)
        print('Contacts saved')
            
    def load(self):
        try:
            with open('classcontacts.json', 'r') as f:
                self.contacts = json.load(f)
        except FileNotFoundError:
            self.contacts = []
        except json.JSONDecodeError:
            self.contacts = []
            
book = ContactBook()
book.load()
book.add('Raja', '0300')
book.show()
book.save()
    