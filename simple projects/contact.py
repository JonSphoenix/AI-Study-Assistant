


#Here's what you'll build. A simple contact book where you can:

#Add a contact (name + phone number)
#See all contacts listed
#Save contacts so they don't disappear when you close 
import json
import tkinter as tk


contacts = []

root = tk.Tk()
root.title('Contacts Book')
root.geometry('600x400')

main_frame = tk.Frame(root, bg='lightblue',  )
main_frame.pack()


def add_contact(name, number):
    new_contact = {'name': name, 'number': number }
    contacts.append(new_contact)
    print('Contact Added')
    
print(contacts)

def show_contact():
    for index, contact in enumerate(contacts):
        print(f'{index + 1}.  {contact['name']} -- {contact['number']}')
        
def save_contacts():
    
    with open ('contacts.json', 'w') as f:
        json.dump(contacts, f)
    print('Saved!')
    root.destroy()
   
def load_contacts():
    global contacts
    try:
        with open ('contacts.json', 'r') as f:
            contacts = json.load(f)
        print("Loaded")
    except FileNotFoundError:
        contacts = []
    except json.JSONDecodeError:
        contacts=[]

contact_frame = tk.Frame(main_frame, bg='lightblue')
contact_frame.pack()

label = tk.Label(contact_frame, text='Name', width=12, bg='lightblue')
label.pack(side=tk.LEFT)

entry = tk.Entry(contact_frame, width=20)
entry.pack()

number_frame = tk.Frame(main_frame, bg='lightblue')
number_frame.pack()

number_label = tk.Label(number_frame, text='Number', width=12, bg='lightblue')
number_label.pack(side=tk.LEFT)

number_entry = tk.Entry(number_frame,width=20 )
number_entry.pack()

def get_data():
    name = entry.get()
    number = number_entry.get()
    add_contact(name, number)
    refresh_display()

button = tk.Button(main_frame, text='Add Contacts', command=get_data)
button.pack(side=tk.RIGHT)

contacts_label = tk.Label(main_frame, text='', bg='lightblue', justify=tk.LEFT)
contacts_label.pack(pady=10)

def refresh_display():
    text = ''
    for index, contact in enumerate(contacts):
        text = text + f"{index+1}. {contact['name']} — {contact['number']}\n"
    contacts_label.config(text=text)


load_contacts()
refresh_display() # should load Raja and Sherii
show_contact()

root.protocol("WM_DELETE_WINDOW", save_contacts)
root.mainloop()

  
        