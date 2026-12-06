
import tkinter as tk
from tkinter import messagebox
import json
import webbrowser


# ==================================================
# 1. BASIC SETTINGS
# ==================================================

STUDENT_FILE = "students.json"
SESSION_FILE = "sessions.json"

DARK_BLUE = "#203864"
PURPLE = "#7656A5"
TEAL = "#279B91"
ORANGE = "#E89B45"
LIGHT_BG = "#F2F5FA"
WHITE = "#FFFFFF"


# ==================================================
# 2. LOAD AND SAVE DATA
# ==================================================

def load_students():
    try:
        with open(STUDENT_FILE, "r") as file:
            data = json.load(file)

        # Add missing information to older student records
        for name in data:
            data[name].setdefault("contact", "")
            data[name].setdefault("offers", [])
            data[name].setdefault("wants", [])

        return data

    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_students():
    with open(STUDENT_FILE, "w") as file:
        json.dump(students, file, indent=4)


def load_sessions():
    try:
        with open(SESSION_FILE, "r") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_sessions():
    with open(SESSION_FILE, "w") as file:
        json.dump(sessions, file, indent=4)


students = load_students()
sessions = load_sessions()


# ==================================================
# 3. MAIN APPLICATION WINDOW
# ==================================================

root = tk.Tk()

root.title("Skill Swap - Learn, Share & Grow")
root.geometry("1050x850")
root.minsize(850, 650)
root.configure(bg=LIGHT_BG)


# ==================================================
# 4. PAGE NAVIGATION
# ==================================================

container = tk.Frame(root, bg=LIGHT_BG)
container.pack(fill="both", expand=True)

pages = {}


def show_page(page_name):
    pages[page_name].tkraise()


# ==================================================
# 5. COMMON HEADER
# ==================================================

def create_header(page, subtitle):

    header = tk.Frame(
        page,
        bg=DARK_BLUE,
        height=105
    )

    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header,
        text="SKILL SWAP",
        font=("Arial", 25, "bold"),
        fg=WHITE,
        bg=DARK_BLUE
    ).pack(pady=(15, 2))

    tk.Label(
        header,
        text=subtitle,
        font=("Arial", 11),
        fg=WHITE,
        bg=DARK_BLUE
    ).pack()


# ==================================================
# 6. COMMON BUTTON FUNCTION
# ==================================================

def make_button(parent, text, color, command):

    return tk.Button(
        parent,
        text=text,
        font=("Arial", 10, "bold"),
        bg=color,
        fg=WHITE,
        activebackground=color,
        activeforeground=WHITE,
        width=18,
        pady=7,
        cursor="hand2",
        command=command
    )


# ==================================================
# 7. NAVIGATION BAR FOR ALL PAGES
# ==================================================

def create_navigation(page, current_page):

    navigation = tk.Frame(
        page,
        bg=WHITE,
        pady=7
    )

    navigation.pack(fill="x")

    # Home button
    make_button(
        navigation,
        "Home",
        DARK_BLUE,
        lambda: show_page("Home")
    ).pack(side="left", padx=12)

    # Manage Skills button
    make_button(
        navigation,
        "Manage Skills",
        PURPLE,
        lambda: show_page("Skills")
    ).pack(side="left", padx=5)

    # Connect and Learn button
    make_button(
        navigation,
        "Connect & Learn",
        TEAL,
        lambda: show_page("Connect")
    ).pack(side="left", padx=5)

    tk.Label(
        navigation,
        text="Current Page: " + current_page,
        font=("Arial", 9, "bold"),
        bg=WHITE,
        fg=DARK_BLUE
    ).pack(side="right", padx=12)


# ==================================================
# 8. PAGE 1 - HOME AND REGISTRATION
# ==================================================

page1 = tk.Frame(container, bg=LIGHT_BG)
page1.place(x=0, y=0, relwidth=1, relheight=1)

pages["Home"] = page1

create_header(page1, "Learn • Share • Grow")
create_navigation(page1, "Home")


tk.Label(
    page1,
    text="Welcome to Skill Swap!",
    font=("Arial", 23, "bold"),
    bg=LIGHT_BG,
    fg=DARK_BLUE
).pack(pady=(35, 8))


tk.Label(
    page1,
    text="Connect with students, exchange skills and learn together.",
    font=("Arial", 12),
    bg=LIGHT_BG,
    fg="#555555"
).pack(pady=5)


# Registration form

register_box = tk.Frame(
    page1,
    bg=WHITE,
    padx=40,
    pady=25,
    highlightbackground="#DDDDDD",
    highlightthickness=1
)

register_box.pack(pady=30)


tk.Label(
    register_box,
    text="Student Registration",
    font=("Arial", 18, "bold"),
    bg=WHITE,
    fg=PURPLE
).pack(pady=10)


tk.Label(
    register_box,
    text="Student Name",
    font=("Arial", 11),
    bg=WHITE
).pack(anchor="w")


name_entry = tk.Entry(
    register_box,
    font=("Arial", 12),
    width=35
)

name_entry.pack(pady=7)


tk.Label(
    register_box,
    text="Contact Number",
    font=("Arial", 11),
    bg=WHITE
).pack(anchor="w")


contact_entry = tk.Entry(
    register_box,
    font=("Arial", 12),
    width=35
)

contact_entry.pack(pady=7)


# Display number of registered students

student_count_label = tk.Label(
    page1,
    text="Registered Students: 0",
    font=("Arial", 12, "bold"),
    bg=LIGHT_BG,
    fg=TEAL
)

student_count_label.pack(pady=10)


def update_count():

    student_count_label.config(
        text="Registered Students: " + str(len(students))
    )


# Register a new student

def add_student():

    name = name_entry.get().strip()
    contact = contact_entry.get().strip()

    clean_contact = contact.replace(" ", "").replace("-", "")

    if name == "" or contact == "":
        messagebox.showwarning(
            "Missing Information",
            "Please enter your name and contact number."
        )
        return

    # Check whether the name is already registered

    if name.lower() in [student.lower() for student in students]:
        messagebox.showwarning(
            "Already Registered",
            "This student name is already registered."
        )
        return

    # Check contact number

    number_to_check = clean_contact

    if number_to_check.startswith("+"):
        number_to_check = number_to_check[1:]

    if not number_to_check.isdigit() or not (10 <= len(number_to_check) <= 15):
        messagebox.showwarning(
            "Invalid Contact",
            "Enter a valid number with 10 to 15 digits."
        )
        return

    # Save student information

    students[name] = {
        "contact": clean_contact,
        "offers": [],
        "wants": []
    }

    save_students()
    update_count()

    name_entry.delete(0, tk.END)
    contact_entry.delete(0, tk.END)

    messagebox.showinfo(
        "Success",
        "Student registered successfully!"
    )


make_button(
    register_box,
    "Register Student",
    PURPLE,
    add_student
).pack(pady=15)


tk.Label(
    page1,
    text="Your skills can help someone else learn!",
    font=("Arial", 12, "italic"),
    bg=LIGHT_BG,
    fg=TEAL
).pack(pady=15)


# ==================================================
# 9. PAGE 2 - MANAGE SKILLS
# ==================================================

page2 = tk.Frame(container, bg=LIGHT_BG)
page2.place(x=0, y=0, relwidth=1, relheight=1)

pages["Skills"] = page2

create_header(page2, "Manage Your Skills")
create_navigation(page2, "Manage Skills")


tk.Label(
    page2,
    text="Share Your Knowledge",
    font=("Arial", 22, "bold"),
    bg=LIGHT_BG,
    fg=DARK_BLUE
).pack(pady=25)


skills_box = tk.Frame(
    page2,
    bg=WHITE,
    padx=40,
    pady=25
)

skills_box.pack(pady=15)


tk.Label(
    skills_box,
    text="Enter Your Registered Name",
    font=("Arial", 11),
    bg=WHITE
).pack(anchor="w")


skill_name_entry = tk.Entry(
    skills_box,
    font=("Arial", 12),
    width=35
)

skill_name_entry.pack(pady=8)


tk.Label(
    skills_box,
    text="Enter Skill",
    font=("Arial", 11),
    bg=WHITE
).pack(anchor="w")


skill_entry = tk.Entry(
    skills_box,
    font=("Arial", 12),
    width=35
)

skill_entry.pack(pady=8)


# Add a skill the student can teach

def add_offer():

    name = skill_name_entry.get().strip()
    skill = skill_entry.get().strip()

    if name not in students:
        messagebox.showwarning(
            "Student Not Found",
            "Please register this student first."
        )
        return

    if skill == "":
        messagebox.showwarning(
            "Missing Skill",
            "Please enter a skill."
        )
        return

    existing_skills = [
        s.lower() for s in students[name]["offers"]
    ]

    if skill.lower() in existing_skills:
        messagebox.showwarning(
            "Already Added",
            "This skill is already in your offered skills."
        )
        return

    students[name]["offers"].append(skill)

    save_students()

    skill_entry.delete(0, tk.END)

    messagebox.showinfo(
        "Success",
        "Your teaching skill has been added!"
    )


# Add a skill the student wants to learn

def add_want():

    name = skill_name_entry.get().strip()
    skill = skill_entry.get().strip()

    if name not in students:
        messagebox.showwarning(
            "Student Not Found",
            "Please register this student first."
        )
        return

    if skill == "":
        messagebox.showwarning(
            "Missing Skill",
            "Please enter a skill."
        )
        return

    existing_skills = [
        s.lower() for s in students[name]["wants"]
    ]

    if skill.lower() in existing_skills:
        messagebox.showwarning(
            "Already Added",
            "This skill is already in your wanted skills."
        )
        return

    students[name]["wants"].append(skill)

    save_students()

    skill_entry.delete(0, tk.END)

    messagebox.showinfo(
        "Success",
        "Your wanted skill has been added!"
    )


make_button(
    skills_box,
    "I Can Teach",
    TEAL,
    add_offer
).pack(pady=10)


make_button(
    skills_box,
    "I Want to Learn",
    ORANGE,
    add_want
).pack(pady=10)


tk.Label(
    page2,
    text="Enter your registered name before adding skills.",
    font=("Arial", 10),
    bg=LIGHT_BG,
    fg="#555555"
).pack(pady=10)


tk.Label(
    page2,
    text="Teach something you know and learn something new!",
    font=("Arial", 11, "italic"),
    bg=LIGHT_BG,
    fg=TEAL
).pack(pady=10)


# ==================================================
# 10. PAGE 3 - CONNECT AND LEARN
# ==================================================

page3 = tk.Frame(container, bg=LIGHT_BG)
page3.place(x=0, y=0, relwidth=1, relheight=1)

pages["Connect"] = page3

create_header(page3, "Search • Connect • Learn")
create_navigation(page3, "Connect & Learn")


# --------------------------------------------------
# SCROLLABLE AREA
# --------------------------------------------------

# The navigation bar stays visible.
# The content below it can be scrolled.

content_area = tk.Frame(page3, bg=LIGHT_BG)
content_area.pack(fill="both", expand=True)

page_canvas = tk.Canvas(
    content_area,
    bg=LIGHT_BG,
    highlightthickness=0
)

page_scrollbar = tk.Scrollbar(
    content_area,
    orient="vertical",
    command=page_canvas.yview
)

scrollable_frame = tk.Frame(
    page_canvas,
    bg=LIGHT_BG
)

scrollable_frame.bind(
    "<Configure>",
    lambda event: page_canvas.configure(
        scrollregion=page_canvas.bbox("all")
    )
)

canvas_window = page_canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="nw"
)


def resize_scroll_frame(event):

    page_canvas.itemconfig(
        canvas_window,
        width=event.width
    )


page_canvas.bind(
    "<Configure>",
    resize_scroll_frame
)

page_canvas.configure(
    yscrollcommand=page_scrollbar.set
)

page_scrollbar.pack(side="right", fill="y")
page_canvas.pack(side="left", fill="both", expand=True)


# Enable mouse-wheel scrolling on Windows

def mouse_scroll(event):

    page_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )


page_canvas.bind_all(
    "<MouseWheel>",
    mouse_scroll
)


# --------------------------------------------------
# SEARCH FOR SKILLS
# --------------------------------------------------

tk.Label(
    scrollable_frame,
    text="Find Your Skill Partner",
    font=("Arial", 21, "bold"),
    bg=LIGHT_BG,
    fg=DARK_BLUE
).pack(pady=12)


search_frame = tk.Frame(
    scrollable_frame,
    bg=WHITE,
    padx=15,
    pady=10
)

search_frame.pack(pady=5)


tk.Label(
    search_frame,
    text="Search for a Skill",
    font=("Arial", 11, "bold"),
    bg=WHITE
).pack()


search_entry = tk.Entry(
    search_frame,
    font=("Arial", 12),
    width=35
)

search_entry.pack(pady=6)


# Result display box

result_box = tk.Text(
    scrollable_frame,
    height=7,
    width=100,
    font=("Arial", 10),
    wrap="word"
)

result_box.pack(pady=8, padx=15)


def display_result(text):

    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, text)


# Search for a particular skill

def search_skill():

    skill = search_entry.get().strip()

    if skill == "":
        messagebox.showwarning(
            "Missing Skill",
            "Please enter a skill to search."
        )
        return

    result = ""

    for name, details in students.items():

        for offered_skill in details["offers"]:

            if skill.lower() in offered_skill.lower():

                result += "Student: " + name + "\n"

                result += (
                    "Contact: "
                    + details.get("contact", "Not provided")
                    + "\n"
                )

                result += "Skill: " + offered_skill + "\n"

                result += "------------------------------\n"

    if result == "":
        result = "No student found offering this skill."

    display_result(result)


# Display all registered students

def show_students():

    result = ""

    if len(students) == 0:
        display_result("No students have registered yet.")
        return

    for name, details in students.items():

        result += "Student: " + name + "\n"

        result += (
            "Contact: "
            + details.get("contact", "Not provided")
            + "\n"
        )

        result += "Skills Offered: "

        if details["offers"]:
            result += ", ".join(details["offers"])
        else:
            result += "None"

        result += "\nSkills Wanted: "

        if details["wants"]:
            result += ", ".join(details["wants"])
        else:
            result += "None"

        result += "\n------------------------------\n"

    display_result(result)


# Find students who can exchange skills with each other

def find_matches():

    result = ""
    names = list(students.keys())
    match_found = False

    for i in range(len(names)):

        for j in range(i + 1, len(names)):

            name1 = names[i]
            name2 = names[j]

            student1 = students[name1]
            student2 = students[name2]

            for skill1 in student1["offers"]:

                for skill2 in student2["offers"]:

                    if skill1.lower() == skill2.lower():
                        continue

                    if (
                        skill1.lower() in [
                            s.lower() for s in student2["wants"]
                        ]
                        and
                        skill2.lower() in [
                            s.lower() for s in student1["wants"]
                        ]
                    ):

                        match_found = True

                        result += "\nSKILL MATCH FOUND!\n"

                        result += (
                            name1 + " can teach: "
                            + skill1 + "\n"
                        )

                        result += (
                            name2 + " can teach: "
                            + skill2 + "\n"
                        )

                        result += (
                            name1 + " Contact: "
                            + student1.get("contact", "Not provided")
                            + "\n"
                        )

                        result += (
                            name2 + " Contact: "
                            + student2.get("contact", "Not provided")
                            + "\n"
                        )

                        result += "------------------------------\n"

    if not match_found:
        result = "No mutual skill matches found yet."

    display_result(result)


# Search buttons

search_buttons = tk.Frame(
    scrollable_frame,
    bg=LIGHT_BG
)

search_buttons.pack(pady=5)


make_button(
    search_buttons,
    "Search Skill",
    TEAL,
    search_skill
).pack(side="left", padx=4)


make_button(
    search_buttons,
    "View All Students",
    PURPLE,
    show_students
).pack(side="left", padx=4)


make_button(
    search_buttons,
    "Find Matches",
    ORANGE,
    find_matches
).pack(side="left", padx=4)


# --------------------------------------------------
# CONTACT A STUDENT
# --------------------------------------------------

contact_frame = tk.Frame(
    scrollable_frame,
    bg=WHITE,
    padx=15,
    pady=10
)

contact_frame.pack(pady=10)


tk.Label(
    contact_frame,
    text="Contact a Student",
    font=("Arial", 13, "bold"),
    bg=WHITE,
    fg=DARK_BLUE
).pack()


tk.Label(
    contact_frame,
    text="Enter the registered student's name:",
    bg=WHITE
).pack(pady=4)


contact_name_entry = tk.Entry(
    contact_frame,
    font=("Arial", 11),
    width=30
)

contact_name_entry.pack(pady=5)


# Get the contact number of a student

def get_contact_number():

    name = contact_name_entry.get().strip()

    # Find name without case sensitivity

    actual_name = None

    for student_name in students:

        if student_name.lower() == name.lower():
            actual_name = student_name
            break

    if actual_name is None:

        messagebox.showwarning(
            "Student Not Found",
            "Please enter a registered student's name."
        )

        return None

    contact = students[actual_name].get("contact", "")

    if contact == "":

        messagebox.showwarning(
            "No Contact",
            "This student has no saved contact number."
        )

        return None

    return contact


# Open the calling option

def call_student():

    contact = get_contact_number()

    if contact is not None:

        number = contact.replace(" ", "").replace("-", "")

        webbrowser.open("tel:" + number)


# Open WhatsApp chat

def whatsapp_student():

    contact = get_contact_number()

    if contact is not None:

        number = contact.replace("+", "")
        number = number.replace(" ", "")
        number = number.replace("-", "")

        # Convert a Pakistani local mobile number to international format

        if number.startswith("0") and len(number) == 11:
            number = "92" + number[1:]

        webbrowser.open(
            "https://wa.me/" + number
        )


contact_buttons = tk.Frame(
    contact_frame,
    bg=WHITE
)

contact_buttons.pack(pady=6)


make_button(
    contact_buttons,
    "Call Student",
    TEAL,
    call_student
).pack(side="left", padx=5)


make_button(
    contact_buttons,
    "WhatsApp Student",
    PURPLE,
    whatsapp_student
).pack(side="left", padx=5)


# --------------------------------------------------
# ARRANGE A LEARNING SESSION
# --------------------------------------------------

session_frame = tk.Frame(
    scrollable_frame,
    bg=WHITE,
    padx=18,
    pady=12
)

session_frame.pack(pady=10)


tk.Label(
    session_frame,
    text="Arrange a Learning Session",
    font=("Arial", 14, "bold"),
    bg=WHITE,
    fg=DARK_BLUE
).grid(
    row=0,
    column=0,
    columnspan=2,
    pady=7
)


# Your registered name

tk.Label(
    session_frame,
    text="Your Registered Name:",
    bg=WHITE
).grid(
    row=1,
    column=0,
    sticky="w",
    pady=5
)

session_name_entry = tk.Entry(
    session_frame,
    font=("Arial", 10),
    width=27
)

session_name_entry.grid(
    row=1,
    column=1,
    pady=5
)


# Partner name

tk.Label(
    session_frame,
    text="Partner's Name:",
    bg=WHITE
).grid(
    row=2,
    column=0,
    sticky="w",
    pady=5
)

partner_entry = tk.Entry(
    session_frame,
    font=("Arial", 10),
    width=27
)

partner_entry.grid(
    row=2,
    column=1,
    pady=5
)


# Learning method

tk.Label(
    session_frame,
    text="Learning Method:",
    bg=WHITE
).grid(
    row=3,
    column=0,
    sticky="w",
    pady=5
)

method_variable = tk.StringVar(value="Face-to-Face")

method_menu = tk.OptionMenu(
    session_frame,
    method_variable,
    "Face-to-Face",
    "Online"
)

method_menu.config(width=23)

method_menu.grid(
    row=3,
    column=1,
    pady=5
)


# Session date

tk.Label(
    session_frame,
    text="Session Date:",
    bg=WHITE
).grid(
    row=4,
    column=0,
    sticky="w",
    pady=5
)

date_entry = tk.Entry(
    session_frame,
    font=("Arial", 10),
    width=27
)

date_entry.grid(
    row=4,
    column=1,
    pady=5
)


# Session time

tk.Label(
    session_frame,
    text="Session Time:",
    bg=WHITE
).grid(
    row=5,
    column=0,
    sticky="w",
    pady=5
)

time_entry = tk.Entry(
    session_frame,
    font=("Arial", 10),
    width=27
)

time_entry.grid(
    row=5,
    column=1,
    pady=5
)


# Meeting place or online link

tk.Label(
    session_frame,
    text="Meeting Place / Online Link:",
    bg=WHITE
).grid(
    row=6,
    column=0,
    sticky="w",
    pady=5
)

location_entry = tk.Entry(
    session_frame,
    font=("Arial", 10),
    width=27
)

location_entry.grid(
    row=6,
    column=1,
    pady=5
)


# Save a learning session

def arrange_session():

    your_name = session_name_entry.get().strip()
    partner_name = partner_entry.get().strip()

    method = method_variable.get()
    session_date = date_entry.get().strip()
    session_time = time_entry.get().strip()
    location = location_entry.get().strip()

    if your_name not in students:

        messagebox.showwarning(
            "Student Not Found",
            "Please enter your registered name."
        )

        return

    if partner_name not in students:

        messagebox.showwarning(
            "Partner Not Found",
            "Please enter a registered partner's name."
        )

        return

    if your_name.lower() == partner_name.lower():

        messagebox.showwarning(
            "Invalid Partner",
            "You cannot arrange a session with yourself."
        )

        return

    if session_date == "" or session_time == "" or location == "":

        messagebox.showwarning(
            "Missing Information",
            "Please complete the date, time and place or link."
        )

        return

    if method == "Face-to-Face":
        location_type = "Meeting Place"
    else:
        location_type = "Online Meeting Link"

    new_session = {
        "student": your_name,
        "partner": partner_name,
        "method": method,
        "date": session_date,
        "time": session_time,
        "location_type": location_type,
        "location": location,
        "status": "Proposed"
    }

    sessions.append(new_session)

    save_sessions()

    messagebox.showinfo(
        "Session Saved",
        "Your learning session proposal has been saved!"
    )

    date_entry.delete(0, tk.END)
    time_entry.delete(0, tk.END)
    location_entry.delete(0, tk.END)


make_button(
    session_frame,
    "Arrange Session",
    TEAL,
    arrange_session
).grid(
    row=7,
    column=0,
    columnspan=2,
    pady=10
)


# --------------------------------------------------
# VIEW SAVED LEARNING SESSIONS
# --------------------------------------------------

def view_sessions():

    if len(sessions) == 0:

        display_result(
            "No learning sessions have been arranged yet."
        )

        return

    result = ""

    for session in sessions:

        result += "\nLEARNING SESSION\n"

        result += (
            "Student: " + session["student"] + "\n"
        )

        result += (
            "Partner: " + session["partner"] + "\n"
        )

        result += (
            "Method: " + session["method"] + "\n"
        )

        result += (
            "Date: " + session["date"] + "\n"
        )

        result += (
            "Time: " + session["time"] + "\n"
        )

        result += (
            session["location_type"] + ": "
            + session["location"] + "\n"
        )

        result += (
            "Status: " + session["status"] + "\n"
        )

        result += "------------------------------\n"

    display_result(result)


make_button(
    scrollable_frame,
    "View Saved Sessions",
    PURPLE,
    view_sessions
).pack(pady=10)


# ==================================================
# 11. START APPLICATION
# ==================================================

update_count()

show_page("Home")

root.mainloop()
