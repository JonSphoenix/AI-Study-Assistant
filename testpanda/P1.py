

import tkinter as tk

root = tk.Tk()
root.title('Goal tracker')
root.geometry('800x600')


#when we click the button a new frame appears
#each frame has written in it week 1, week 2 etc


week_count = 0

def week_added():
    
    global week_count
    week_count = week_count + 1
    
    my_frame = tk.Frame(root, bg='lightblue', bd=2)
    my_frame.pack(padx=20, pady=20)

    label = tk.Label(my_frame, text=f'week{week_count}')
    label.pack()
    
   
    
    
    
button = tk.Button(root, text='Add Week', command=week_added)
button.pack()

root.mainloop()