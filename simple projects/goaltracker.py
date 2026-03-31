import tkinter as tk 
from tkinter import simpledialog
import json

root = tk.Tk()
root.title('Goal Tracker')
root.geometry('800x600')

DAYS = ['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY', 'SATURDAY', 'SUNDAY']
WEEKS = []

canvas = tk.Canvas(root, bg='#f0f4f8')
scrollbar = tk.Scrollbar(root, orient=tk.VERTICAL, command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

main_frame = tk.Frame(canvas, bg='#f0f4f8')
canvas.create_window((0,0), window=main_frame, anchor='nw')

def update_scroll(event):
    canvas.configure(scrollregion=canvas.bbox('all'))
    
main_frame.bind('<Configure>', update_scroll)

def on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta/120)), 'units')
    
canvas.bind_all('<MouseWheel>', on_mousewheel)

week_data = []
week_count = 0

def create_week(title):
    days = []
    for day_name in DAYS:
        day = {'name': day_name, 'goal': '', 'done':False}
        days.append(day)
    return{'title':title, 'days':days}

def save_data():
    with open ('goals.json', 'w') as f:
        json.dump(week_data, f)
    print('Saved!')
    root.destroy()
    
def load_data():
    global week_data
    try:
        with open('goals.json', 'r') as f:
            week_data = json.load(f)
        print('Loaded!')
    except FileNotFoundError:
        week_data = []

def rebuild_ui():
    for week_index, week in enumerate(week_data):
        my_frame = tk.Frame(main_frame, bg='lightblue', bd=3)
        my_frame.pack(padx=20, pady=20)
        
        label = tk.Label(my_frame, text=f'week {week_index + 1} - {week['title']}')
        label.pack()
        
        for day_index, day in enumerate(week['days']):
            row_frame = tk.Frame(my_frame, bg='lightblue')
            row_frame.pack(pady= 2)
            
            day_label = tk.Label(row_frame, text=day['name'], width=12, bg='lightblue')
            day_label.pack(side=tk.LEFT)
            
            entry = tk.Entry(row_frame, width=30)
            entry.insert(0, day['goal'])
            entry.pack(side=tk.LEFT, padx=5)
            
            def save_goal (event, index = day_index, e=entry, wi = week_index):
                week_data[wi]['days'][index]['goal'] = e.get()
                
            entry.bind('<FocusOut>', save_goal)
            
            done_var = tk.BooleanVar(value=day['done'])
            
            def save_done (dv=done_var, index = day_index, wi = week_index):
                week_data[wi]['days'][index]['done'] = dv.get()
                
            checkbox = tk.Checkbutton(row_frame, bg='lightblue', variable=done_var, command=save_done)
            checkbox.pack(side=tk.LEFT)

def week_added():
    title = simpledialog.askstring("New Week", 'What is this weeks topic?')
    if title is None or title == '':
        return
    
    global week_count
    week_count = week_count + 1
    
    new_week = create_week(title)
    week_data.append(new_week)
    
    my_frame = tk.Frame(main_frame, bg='lightblue', bd=3)
    my_frame.pack(padx=20, pady=20)
    
    label = tk.Label(my_frame, text=f'Week {week_count} - {title}')
    label.pack()
    
    for day_index, day_name in enumerate(DAYS):
        row_frame = tk.Frame(my_frame, bg='lightblue')
        row_frame.pack(pady=2)

        day_label = tk.Label(row_frame, text=day_name, width=12, bg='lightblue')
        day_label.pack(side=tk.LEFT)

        entry = tk.Entry(row_frame, width=30)
        entry.pack(side=tk.LEFT, padx=5)
        
        def save_goal(event, index = day_index, e=entry):
            typed_text = e.get()
            week_data[-1]['days'][index]['goal'] = typed_text
            print(week_data[-1]['days'][index])
        
        entry.bind('<FocusOut>', save_goal)
        
        done_var =  tk.BooleanVar(value=False)

        
        def save_done  (dv=done_var, index=day_index):
            week_data[-1]['days'][index]['done'] = dv.get()
            print(week_data[-1]['days'][index])
        checkbox = tk.Checkbutton(row_frame, bg='lightblue', variable=done_var, command=save_done)

        checkbox.pack(side=tk.LEFT)
        

        
button = tk.Button(root, text='Add Week', command=week_added)
button.pack(pady=10)

load_data()
rebuild_ui()
root.protocol("WM_DELETE_WINDOW", save_data)
root.mainloop()