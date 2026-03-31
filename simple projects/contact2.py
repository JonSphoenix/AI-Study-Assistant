import json
import tkinter as tk

contacts = []

root = tk.Tk()
root.title('Contacts Book')
root.geometry('600x400')

main_frame = tk.Frame(root, bg='lightblue')
main_frame.pack()


def add_contacts(name, number ):
    new_contact = {'name' : name, 'number': number }
    contacts.append(contacts)
    print('Contacts Added')

def save_contacts():
    with open('contacts2.json', 'w') as f:
        json.dump(contacts, f)
        
    print('Contacts saved!')

def load_contacts():
    global contacts
    try:
        with open ('contacts2.json', 'r') as f:
            json.load(f)
    except FileNotFoundError:
        contacts = []
    except json.JSONDecodeError:
        contacts = []
            
def display_contacts():
    for index, contact in enumerate(contacts):
        print(f'{index + 1}. {contact['name']} -- {contact['number']}')

contact_frame = tk.Frame(main_frame, bg='lightblue')
contact_frame.pack()

name_label = tk.Label(contact_frame, text='Name', bg='lightblue', width=12)
name_label.pack(side=tk.LEFT)

name_entry = tk.Entry(contact_frame, width=20)
name_entry.pack(side=tk.LEFT)

number_frame = tk.Frame(main_frame, bg='lightblue')
number_frame.pack(side=tk.LEFT)

number_label = tk.Label(number_frame, text='Number', bg='lightblue', width=12)
number_label.pack()

number_entry = tk.Entry(number_label, width=20)
number_entry.pack(side=tk.LEFT)


button = tk.Button(main_frame, text='Add Contacts', bg='lightblue')
button.pack(side=tk.RIGHT)

root.mainloop()