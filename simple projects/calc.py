

import tkinter as tk
from tkinter import simpledialog  # This gives us popup input boxes — built into tkinter

# ─────────────────────────────────────────────
# DATA LAYER
# This is just Python — no Tkinter here at all.
# Think of this as the "memory" of the app.
# We store everything in a plain Python list.
# ─────────────────────────────────────────────

weeks_data = []
# weeks_data will look like this when filled:
# [
#   {
#     "title": "Basic Python",
#     "days": [
#       {"name": "Monday",    "goal": "Loops",      "done": False},
#       {"name": "Tuesday",   "goal": "Conditions", "done": True},
#       ...
#     ]
#   },
#   { ... week 2 ... }
# ]

# WHY a list of dicts?
# A list because we can have many weeks, and lists are ordered.
# A dict because each week has named properties (title, days).
# This mirrors how you'd think about it in plain English.

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


# ─────────────────────────────────────────────
# WEEK CREATION LOGIC
# ─────────────────────────────────────────────

def create_week_data(title):
    """
    This function builds one week as a dictionary.
    It's pure Python — no Tkinter involved.
    
    WHY a separate function?
    Because creating the data and displaying it are two different jobs.
    Keep them separate. This makes debugging much easier.
    """
    days = []
    for day_name in DAYS:
        # Each day starts with an empty goal and not done
        days.append({
            "name": day_name,
            "goal": "",       # User hasn't typed anything yet
            "done": False     # Checkbox starts unchecked
        })
    
    return {
        "title": title,
        "days": days
    }


# ─────────────────────────────────────────────
# ROOT WINDOW SETUP
# ─────────────────────────────────────────────

root = tk.Tk()
root.title("Goal Tracker")
root.geometry("900x650")
root.configure(bg="#f0f4f8")

# WHY configure bg?
# The default Tkinter window is grey and ugly.
# Setting a background color makes everything look intentional.


# ─────────────────────────────────────────────
# TOP BAR
# ─────────────────────────────────────────────

top_bar = tk.Frame(root, bg="#1e293b", pady=12)
top_bar.pack(fill=tk.X)
# fill=tk.X means: stretch horizontally across the full window width
# tk.X is just a constant that means "horizontal direction"

tk.Label(
    top_bar,
    text="📋  Goal Tracker",
    font=("Helvetica", 18, "bold"),
    bg="#1e293b",
    fg="white"
).pack(side=tk.LEFT, padx=20)
# side=tk.LEFT means: pack this widget to the left side of its container
# padx=20 means: add 20 pixels of space on the left and right

add_btn = tk.Button(
    top_bar,
    text="+ Add Week",
    font=("Helvetica", 11, "bold"),
    bg="#3b82f6",
    fg="white",
    relief=tk.FLAT,        # FLAT removes the 3D border look
    padx=14,
    pady=6,
    cursor="hand2"         # Changes mouse cursor to a hand on hover
)
add_btn.pack(side=tk.RIGHT, padx=20)
# side=tk.RIGHT pushes this button to the right side of the top_bar


# ─────────────────────────────────────────────
# SCROLLABLE AREA
# This is slightly advanced but very important.
# Without scrolling, if you add many weeks the
# content goes off screen and you can't reach it.
# ─────────────────────────────────────────────

# HOW SCROLLING WORKS IN TKINTER:
# Tkinter can't scroll a Frame directly.
# The trick is: Canvas → Frame inside Canvas → Scrollbar attached to Canvas
# It sounds complex but follow the 4 steps below.

# Step 1: A Canvas widget (it's like a drawing board that supports scrolling)
canvas = tk.Canvas(root, bg="#f0f4f8", highlightthickness=0)
# highlightthickness=0 removes the default focus border around the canvas

# Step 2: A Scrollbar attached to the canvas
scrollbar = tk.Scrollbar(root, orient=tk.VERTICAL, command=canvas.yview)
# orient=tk.VERTICAL means it scrolls up/down
# command=canvas.yview links the scrollbar movement to the canvas view

# Step 3: Tell the canvas to update the scrollbar when content changes
canvas.configure(yscrollcommand=scrollbar.set)

# Step 4: Pack them side by side
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)   # fill=tk.Y stretches it vertically
canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Now create a Frame INSIDE the canvas — this is where our weeks will live
scrollable_frame = tk.Frame(canvas, bg="#f0f4f8")

# Place the frame inside the canvas at coordinates (0, 0)
canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
# anchor="nw" means top-left corner (north-west)

def on_frame_configure(event):
    """
    Called every time the scrollable_frame changes size (e.g. when we add a week).
    We tell the canvas to update its scroll region to match the new frame size.
    
    WHY bind to <Configure>?
    <Configure> is an event that fires whenever a widget's size changes.
    Without this, scrolling wouldn't know how much content there is.
    """
    canvas.configure(scrollregion=canvas.bbox("all"))
    # bbox("all") returns the bounding box of all items in the canvas

scrollable_frame.bind("<Configure>", on_frame_configure)

def on_canvas_configure(event):
    """
    Called when the canvas itself is resized (e.g. window resize).
    We make the inner frame match the canvas width so it doesn't look narrow.
    """
    canvas.itemconfig(canvas_window, width=event.width)

canvas.bind("<Configure>", on_canvas_configure)

def on_mousewheel(event):
    """
    Allows scrolling with the mouse wheel.
    Without this, the scrollbar works but mouse wheel does nothing.
    
    WHY divide by 120?
    On Windows, event.delta comes in multiples of 120.
    Dividing gives us a scroll of 1 unit per wheel click.
    The negative sign: scrolling down (negative delta) moves view down (positive direction).
    """
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", on_mousewheel)


# ─────────────────────────────────────────────
# WEEK WIDGET BUILDER
# This is the heart of the app.
# For each week in weeks_data, this function
# builds all the Tkinter widgets for it.
# ─────────────────────────────────────────────

def build_week_widget(week_index):
    """
    week_index: which week in weeks_data to display (0, 1, 2, ...)
    
    WHY use an index instead of passing the week dict directly?
    Because when the user checks a checkbox or types a goal,
    we need to update weeks_data. To do that we need to know
    WHERE in the list this week lives. The index gives us that.
    """
    week = weeks_data[week_index]

    # Outer card frame
    card = tk.Frame(
        scrollable_frame,
        bg="white",
        bd=1,
        relief=tk.SOLID,   # SOLID gives a visible border — makes it look like a card
        padx=16,
        pady=12
    )
    card.pack(fill=tk.X, padx=20, pady=10)
    # fill=tk.X: stretch card to full width
    # padx/pady: space around the card

    # ── Week Header ──
    header_frame = tk.Frame(card, bg="white")
    header_frame.pack(fill=tk.X, pady=(0, 10))

    week_num_label = tk.Label(
        header_frame,
        text=f"Week {week_index + 1}",   # f-string: embeds variable inside string
        font=("Helvetica", 10),
        fg="#64748b",
        bg="white"
    )
    week_num_label.pack(side=tk.LEFT)
    # week_index + 1 because humans count from 1, Python from 0

    title_label = tk.Label(
        header_frame,
        text=week["title"],              # Pull title from our data dictionary
        font=("Helvetica", 14, "bold"),
        fg="#1e293b",
        bg="white"
    )
    title_label.pack(side=tk.LEFT, padx=(8, 0))

    # Progress label on the right side of the header
    # We'll update this whenever a checkbox changes
    progress_label = tk.Label(
        header_frame,
        text="",
        font=("Helvetica", 10),
        fg="#64748b",
        bg="white"
    )
    progress_label.pack(side=tk.RIGHT)

    def update_progress():
        """
        Counts how many goals are done this week and updates the label.
        
        WHY a nested function?
        Because it needs access to `week` and `progress_label` which
        are defined in the enclosing function (build_week_widget).
        Python allows functions inside functions — inner functions can
        "see" variables from the outer function. This is called a closure.
        """
        total = len([d for d in week["days"] if d["goal"] != ""])
        done  = len([d for d in week["days"] if d["done"]])
        # List comprehension: [item for item in list if condition]
        # This creates a new list of only the items matching the condition
        # len() counts how many are in it
        
        if total == 0:
            progress_label.config(text="No goals set")
        else:
            progress_label.config(text=f"{done}/{total} done")

    # ── Day Rows ──
    for day_index, day in enumerate(week["days"]):
        # enumerate() gives us both the index (0,1,2...) AND the value
        # Without enumerate we'd only get the value and couldn't track position
        
        day_row = tk.Frame(card, bg="#f8fafc", pady=4)
        day_row.pack(fill=tk.X, pady=2)

        # Day name label (Monday, Tuesday, etc.)
        tk.Label(
            day_row,
            text=day["name"],
            font=("Helvetica", 10, "bold"),
            width=10,         # Fixed width so all day labels align perfectly
            anchor="w",       # anchor="w" means text aligns to the left (west)
            bg="#f8fafc",
            fg="#374151"
        ).pack(side=tk.LEFT, padx=(8, 4))

        # Goal text entry box
        goal_var = tk.StringVar(value=day["goal"])
        # StringVar is a special Tkinter variable that a widget can "watch"
        # When the StringVar changes, connected widgets update automatically
        # We initialize it with whatever goal is already saved (could be empty)

        goal_entry = tk.Entry(
            day_row,
            textvariable=goal_var,
            font=("Helvetica", 10),
            fg="#1e293b",
            bg="white",
            relief=tk.SOLID,
            bd=1,
            width=30
        )
        goal_entry.pack(side=tk.LEFT, padx=4)

        # Checkbox
        done_var = tk.BooleanVar(value=day["done"])
        # BooleanVar: like StringVar but holds True/False
        # Perfect for checkboxes

        def make_checkbox_callback(di, gv, dv):
            """
            WHY this wrapper function?
            This is one of the trickiest beginner Python gotchas.
            
            If we wrote the callback directly using day_index and goal_var,
            ALL 7 checkboxes would end up sharing the LAST value of those
            variables (because the loop finishes before any checkbox is clicked).
            
            The fix: wrap the callback in a function with default arguments.
            Default arguments are captured AT THE TIME the function is defined,
            not when it's called. So each checkbox gets its own frozen copy.
            
            di = day_index (frozen copy)
            gv = goal_var  (frozen copy)
            dv = done_var  (frozen copy)
            """
            def callback():
                week["days"][di]["goal"] = gv.get()   # Save current goal text
                week["days"][di]["done"] = dv.get()   # Save checkbox state
                update_progress()
            return callback

        checkbox = tk.Checkbutton(
            day_row,
            variable=done_var,
            command=make_checkbox_callback(day_index, goal_var, done_var),
            bg="#f8fafc",
            activebackground="#f8fafc",
            cursor="hand2"
        )
        checkbox.pack(side=tk.LEFT, padx=4)

        # "Done" text label that appears next to checkbox when checked
        status_label = tk.Label(
            day_row,
            text="✓ Done" if day["done"] else "",
            font=("Helvetica", 9),
            fg="#22c55e",
            bg="#f8fafc",
            width=6
        )
        status_label.pack(side=tk.LEFT)

        def make_status_updater(sl, dv):
            """Same frozen-copy trick for the status label updater."""
            def update_status():
                sl.config(text="✓ Done" if dv.get() else "")
            return update_status

        # We're overriding the checkbox command to also update the status label
        # We chain both actions together in a new lambda
        status_updater = make_status_updater(status_label, done_var)
        original_cmd = make_checkbox_callback(day_index, goal_var, done_var)

        def combined_cmd(oc=original_cmd, su=status_updater):
            oc()
            su()
        checkbox.config(command=combined_cmd)

        # Save goal text when user clicks away from the entry box
        def make_save_goal(di, gv):
            """Same frozen-copy pattern."""
            def save_goal(event):
                # event is passed automatically by Tkinter when a bind fires
                week["days"][di]["goal"] = gv.get()
                update_progress()
            return save_goal

        goal_entry.bind("<FocusOut>", make_save_goal(day_index, goal_var))
        # <FocusOut> fires when the user clicks away from the text box
        # This is how we auto-save without needing a "Save" button

    update_progress()  # Set initial progress text when week is first created


# ─────────────────────────────────────────────
# ADD WEEK HANDLER
# This runs when the user clicks "+ Add Week"
# ─────────────────────────────────────────────

def add_week():
    """
    1. Ask user for a week title via a popup
    2. Create the data for that week
    3. Build the widget for it
    """
    title = simpledialog.askstring(
        "New Week",
        "What is this week's focus? (e.g. 'Basic Python')",
        parent=root
    )
    # askstring shows a popup with a text input
    # It returns whatever the user typed, or None if they cancelled

    if title is None or title.strip() == "":
        return   # User cancelled or typed nothing — do nothing
    
    new_week = create_week_data(title.strip())
    # .strip() removes accidental spaces at the start/end

    weeks_data.append(new_week)
    # append() adds the new week to the END of our list

    build_week_widget(len(weeks_data) - 1)
    # len(weeks_data) - 1 gives us the index of the week we just added
    # (if there are 3 weeks, indices are 0,1,2 — the last one is index 2 = len-1)

add_btn.config(command=add_week)
# We defined add_week AFTER creating the button, so we attach the
# command here. config() lets you change a widget's properties after creation.


# ─────────────────────────────────────────────
# START THE APP
# ─────────────────────────────────────────────

root.mainloop()
# mainloop() hands control to Tkinter.
# It sits in a loop, waiting for events (clicks, keypresses, etc.)
# and calling the appropriate functions when they happen.
# Your code "lives" in this loop until the window is closed.