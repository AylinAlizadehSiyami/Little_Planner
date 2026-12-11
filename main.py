from tkinter import *
from tkinter import messagebox
import os
from time import *
import pandas as pd
import numpy as np
df=pd.DataFrame(columns=['num','task','date','start_time','finish_time'])

bg_color="#FFEFF5"
button_color="#E8608F"
nav_color="white"
text_color="#2B2B33"
box_color="white"
font_name="Arial"

root=Tk()

root.geometry()
root.title("Little Planner")
root.geometry("1000x650+200+50")
icon=PhotoImage(file=r"image\\logo.png")
root.iconphoto(True, icon)

def reset_buttons():
    for a in (home_button, timer_button, today_button, todo_button, themes_button):
        a.config(bg=nav_color, fg=text_color, activebackground=nav_color, activeforeground=text_color)

def go_home():
    reset_buttons()
    home_button.config(bg=button_color, fg="white", activebackground=button_color, activeforeground="white")
    home_page.tkraise()

def go_timer():
    reset_buttons()
    timer_button.config(bg=button_color, fg="white", activebackground=button_color, activeforeground="white")
    timer_page.tkraise()

def go_today():
    reset_buttons()
    today_button.config(bg=button_color, fg="white", activebackground=button_color, activeforeground="white")
    today_page.tkraise()

def go_todo():
    reset_buttons()
    todo_button.config(bg=button_color, fg="white", activebackground=button_color, activeforeground="white")
    todo_page.tkraise()

def go_themes():
    reset_buttons()
    themes_button.config(bg=button_color, fg="white", activebackground=button_color, activeforeground="white")
    themes_page.tkraise()

top_menu=Frame(root, bg=bg_color, width=1000, height=60)
top_menu.place(x=0, y=0)
top_menu.pack_propagate(False)

home_button=Button(top_menu, text="Home", font=(font_name, 14, "bold"), bg=nav_color, fg=text_color, bd=4, padx=30, pady=14, cursor="hand2", command=go_home)
home_button.pack(side=LEFT)

timer_button=Button(top_menu, text="Timer", font=(font_name, 14, "bold"), bg=nav_color, fg=text_color, bd=4, padx=30, pady=14, cursor="hand2", command=go_timer)
timer_button.pack(side=LEFT)

today_button=Button(top_menu, text="Today", font=(font_name, 14, "bold"), bg=nav_color, fg=text_color, bd=4, padx=30, pady=14, cursor="hand2", command=go_today)
today_button.pack(side=LEFT)
todo_button=Button(top_menu, text="To-Do List", font=(font_name, 14, "bold"), bg=nav_color, fg=text_color, bd=4, padx=30, pady=14, cursor="hand2", command=go_todo)
todo_button.pack(side=LEFT)
themes_button=Button(top_menu, text="Themes", font=(font_name, 14, "bold"), bg=nav_color, fg=text_color, bd=4, padx=30, pady=14, cursor="hand2", command=go_themes)
themes_button.pack(side=LEFT)
home_page=Frame(root, bg=bg_color, width=1000, height=590)
timer_page=Frame(root, bg=bg_color, width=1000, height=590)
today_page=Frame(root, bg=bg_color, width=1000, height=590)
todo_page=Frame(root, bg=bg_color, width=1000, height=590)
themes_page=Frame(root, bg=bg_color, width=1000, height=590)

for page in (home_page, timer_page, today_page, todo_page, themes_page):
    page.place(x=0, y=60)
    page.pack_propagate(False)


#home_page
def about_me():
    info_label.config(text="In The Name Of God\n\n-Title: Bachelor's Computer Engineering Project\n\n-Name Of The Project: Little Planner\n\n-Student Name: Aylin Alizadeh\n\n-University Professor's Name: DR.Noori\n\n-Azad University",
                    font=(font_name, 14),
                    fg=text_color)

def about_app():
    info_label.config(text="Little Planner is a simple everyday planner.\n\n-Timer:\ntime your study or exercise and save the minutes.\n\n-Today:\ntrack water (up to 10 glasses),\nsleep (up to 12 hours) and mood,\nand write short diary notes.\n\n-To-Do List:\nadd tasks, tick them when done, delete extras.\n\n-Themes:\nchoose from 2 colors, light or dark.",
                      font=(font_name, 14),
                      fg=text_color)

home_title=Label(home_page, text="Welcome to Little Planner!", font=(font_name, 32, "bold"),
                 fg=text_color, bg=bg_color)
home_title.pack(pady=20)

def update():
    time_string=strftime("%I:%M:%S %p")
    time_label.config(text=time_string)
    day_string=strftime("%A")
    day_label.config(text=day_string)
    date_string=strftime("%B %d, %Y")
    date_label.config(text=date_string)
    root.after(1000, update)

clock_box=Frame(home_page, bg=box_color, width=480, height=150)
clock_box.place(x=30, y=100)
clock_box.pack_propagate(False)

time_label=Label(clock_box, font=(font_name, 40, "bold"), fg=button_color, bg=box_color)
time_label.pack(pady=5)
day_label=Label(clock_box, font=(font_name, 18, "bold"), fg=text_color, bg=box_color)
day_label.pack()
date_label=Label(clock_box, font=(font_name, 16), fg=text_color, bg=box_color)
date_label.pack()
update()

home_dog=PhotoImage(file=r"image\\home_dog.png")
home_dog=home_dog.subsample(2, 2)
dog_label=Label(home_page, image=home_dog, bg=bg_color)
dog_label.place(x=165, y=270)

info_label=Label(home_page, text="Click one of the buttons below to read more.", font=(font_name, 14), fg=button_color, bg=box_color, justify=LEFT, width=40, height=15)
info_label.place(x=545, y=110)

about_me_button=Button(home_page, text="About the creator", font=(font_name, 15, "bold"), bg=button_color, fg="white", activebackground=button_color, activeforeground="white", bd=3, padx=25, pady=10, cursor="hand2", command=about_me)
about_me_button.place(x=300, y=490)

about_app_button=Button(home_page, text="About the app", font=(font_name, 15, "bold"), bg=button_color, fg="white", activebackground=button_color, activeforeground="white", bd=3, padx=25, pady=10, cursor="hand2", command=about_app)
about_app_button.place(x=530, y=490)


#timer_page
timer_mode="study"
study_seconds=0
exercise_seconds=0
timer_running=False

def show_time():
    if timer_mode=="study":
        total=study_seconds
    else:
        total=exercise_seconds
    hours=total//3600
    minutes=(total%3600)//60
    seconds=total%60
    timer_label.config(text="%02d:%02d:%02d"%(hours, minutes, seconds))

def count():
    global study_seconds, exercise_seconds
    if timer_running:
        if timer_mode=="study":
            study_seconds+=1
        else:
            exercise_seconds+=1
        show_time()
    root.after(1000, count)

def start_timer():
    global timer_running
    timer_running=True

def pause_timer():
    global timer_running
    timer_running=False

def reset_timer():
    global study_seconds, exercise_seconds, timer_running
    timer_running=False
    if timer_mode=="study":
        study_seconds=0
    else:
        exercise_seconds=0
    show_time()

def add_minutes():
    global study_seconds, exercise_seconds
    text=minutes_entry.get()
    if text.isdigit():
        if timer_mode=="study":
            study_seconds+=int(text)*60
        else:
            exercise_seconds+=int(text)*60
        show_time()
    else:
        messagebox.showwarning(title="Warning", message="Please enter the minutes as a number.")
    minutes_entry.delete(0, END)

def study_mode():
    global timer_mode, timer_running
    timer_running=False
    timer_mode="study"
    study_button.config(bg=button_color, fg="white", activebackground=button_color, activeforeground="white")
    exercise_button.config(bg=nav_color, fg=text_color, activebackground=nav_color, activeforeground=text_color)
    add_label.config(text="Add minutes to Study:")
    show_time()

def exercise_mode():
    global timer_mode, timer_running
    timer_running=False
    timer_mode="exercise"
    exercise_button.config(bg=button_color, fg="white", activebackground=button_color, activeforeground="white")
    study_button.config(bg=nav_color, fg=text_color, activebackground=nav_color, activeforeground=text_color)
    add_label.config(text="Add minutes to Exercise:")
    show_time()

timer_title=Label(timer_page, text="Timer", font=(font_name, 32, "bold"), fg=text_color, bg=bg_color)
timer_title.pack(pady=20)

study_button=Button(timer_page, text="Study", font=(font_name, 14, "bold"), width=10, bd=3, pady=6, cursor="hand2", command=study_mode)
study_button.place(x=355, y=95)

exercise_button=Button(timer_page, text="Exercise", font=(font_name, 14, "bold"), width=10, bd=3, pady=6, cursor="hand2", command=exercise_mode)
exercise_button.place(x=505, y=95)
timer_box=Frame(timer_page, bg=box_color, width=600, height=150)
timer_box.place(x=200, y=165)
timer_box.pack_propagate(False)
timer_label=Label(timer_box, font=(font_name, 60, "bold"), fg=button_color, bg=box_color)
timer_label.pack(pady=20)

start_button=Button(timer_page, text="Start", font=(font_name, 14, "bold"), bg=button_color, fg="white", activebackground=button_color, activeforeground="white", bd=3, width=8, padx=20, pady=8, cursor="hand2", command=start_timer)
start_button.place(x=195, y=345)
pause_button=Button(timer_page, text="Pause", font=(font_name, 14, "bold"), bg=button_color, fg="white", activebackground=button_color, activeforeground="white", bd=3, width=8, padx=20, pady=8, cursor="hand2", command=pause_timer)
pause_button.place(x=420, y=345)
reset_button=Button(timer_page, text="Reset", font=(font_name, 14, "bold"), bg=button_color, fg="white", activebackground=button_color, activeforeground="white", bd=3, width=8, padx=20, pady=8, cursor="hand2", command=reset_timer)
reset_button.place(x=645, y=345)

add_label=Label(timer_page, font=(font_name, 14), fg=text_color, bg=bg_color)
add_label.place(x=250, y=445)

minutes_entry=Entry(timer_page, font=(font_name, 14), bg=box_color, bd=3, width=8)
minutes_entry.place(x=495, y=445)

add_button=Button(timer_page, text="Add", font=(font_name, 14, "bold"), bg=button_color, fg="white", activebackground=button_color, activeforeground="white", bd=3, padx=20, pady=4, cursor="hand2", command=add_minutes)
add_button.place(x=605, y=438)

study_mode()
count()


#todey_page
dog1=PhotoImage(file=r"image\\dog1.png")
dog_label1=Label(today_page, image=dog1, bg=bg_color)
dog_label1.place(x=600, y=40)

diary_label=Label(today_page, text="About my day:", font=(font_name, 14, "bold"), fg=text_color, bg=bg_color)
diary_label.place(x=530, y=285)

diary_text=Text(today_page, bg=box_color, fg=text_color, font=(font_name, 13), height=9, width=40, padx=10, pady=10)
diary_text.place(x=530, y=320)

left_box=Frame(today_page, bg=box_color, width=470, height=435)
left_box.place(x=30, y=90)
left_box.pack_propagate(False)

water=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
sleep=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
emoji_folder=r"image\\emoji"
mood=sorted(f[:-4] for f in os.listdir(emoji_folder) if f.lower().endswith(".png"))
mood_images=[]
for name in mood:
    img=PhotoImage(file=os.path.join(emoji_folder, name+".png"))
    mood_images.append(img.subsample(9, 9))

a=IntVar()
b=IntVar()
c=StringVar()

water_label=Label(left_box, text="Water (glasses):", font=(font_name, 14, "bold"), fg=text_color, bg=box_color)
water_label.place(x=20, y=15)

sleep_label=Label(left_box, text="Sleep (hours):", font=(font_name, 14, "bold"), fg=text_color, bg=box_color)
sleep_label.place(x=20, y=135)

mood_label=Label(left_box, text="Mood:", font=(font_name, 14, "bold"), fg=text_color, bg=box_color)
mood_label.place(x=20, y=265)

for index in range(len(water)):
    water_button=Radiobutton(left_box, text=str(water[index]), variable=a, value=water[index], font=(font_name, 12, "bold"), width=5, bd=3, pady=4, indicatoron=0, bg=bg_color, fg=text_color, activebackground=button_color, activeforeground="white", selectcolor=button_color)
    water_button.place(x=20+65*(index %5), y=50+50*(index//5))

for index in range(len(sleep)):
    sleep_button=Radiobutton(left_box, text=str(sleep[index]), variable=b, value=sleep[index], font=(font_name, 12, "bold"), width=5, bd=3, pady=4, indicatoron=0, bg=bg_color, fg=text_color, activebackground=button_color, activeforeground="white", selectcolor=button_color)
    sleep_button.place(x=20+65*(index %6), y=170+50*(index//6))

for index in range(len(mood)):
    mood_button=Radiobutton(left_box, image=mood_images[index], variable=c, value=mood[index], width=50, height=50, bd=3, indicatoron=0, bg=bg_color, activebackground=button_color, selectcolor=button_color)
    mood_button.place(x=20+65*(index %5), y=290+60*(index//5))





#todolist_page
task_buttons=[]
task_vars=[]

def add_task(text):
    pass

def save():
    a=first.get()
    b=second.get()n    c=third.get()
    d=forth.get()
    global df
    if len(task_buttons)>=12:
            messagebox.showwarning(title="Warning", message="The list is full. Delete some tasks first.")
    elif a and b and c and d:
        df=pd.DataFrame(data=np.concat([df,[[len(df),a,b,c,d]]],axis=0),columns=['num','task','date','start_time','finish_time'])
        add_task(a+"  |  "+b+"  |  "+c+" - "+d)
        first.delete(0,END)
        second.delete(0,END)
        third.delete(0,END)
        forth.delete(0,END)
        todo_checkbox1.config(text=f"Task 1 : {' '.join(df.values[-1])}" if len(df) > 0 else "Task 1")
        todo_checkbox2.config(text=f"Task 2 : {' '.join(df.values[-2])}" if len(df) > 1 else "Task 2")
        todo_checkbox3.config(text=f"Task 3 : {' '.join(df.values[-3])}" if len(df) > 2 else "Task 3")
        todo_checkbox4.config(text=f"Task 4 : {' '.join(df.values[-4])}" if len(df) > 3 else "Task 4")
        todo_checkbox5.config(text=f"Task 5 : {' '.join(df.values[-5])}" if len(df) > 4 else "Task 5")
        todo_checkbox6.config(text=f"Task 6 : {' '.join(df.values[-6])}" if len(df) > 5 else "Task 6")
        todo_checkbox7.config(text=f"Task 7 : {' '.join(df.values[-7])}" if len(df) > 6 else "Task 7")
        todo_checkbox8.config(text=f"Task 8 : {' '.join(df.values[-8])}" if len(df) > 7 else "Task 8")
        todo_checkbox9.config(text=f"Task 9 : {' '.join(df.values[-9])}" if len(df) > 8 else "Task 9")
        todo_checkbox10.config(text=f"Task 10 : {' '.join(df.values[-10])}" if len(df) > 9 else "Task 10")
        todo_checkbox11.config(text=f"Task 11 : {' '.join(df.values[-11])}" if len(df) > 10 else "Task 11")
        todo_checkbox12.config(text=f"Task 12 : {' '.join(df.values[-12])}" if len(df) > 11 else "Task 12")
        print(df)
    else:
        messagebox.showwarning(title="Warning", message="Please fill in all fields.")
        print('fill all')

def delete():
    if len(df) > 0:
        df.drop(df.index[-1], inplace=True)
    else:
        messagebox.showwarning(title="Warning", message="No tasks to delete.")
    todo_checkbox1.config(text=f"Task 1 : {' '.join(df.values[-1])}" if len(df) > 0 else "Task 1")
    todo_checkbox2.config(text=f"Task 2 : {' '.join(df.values[-2])}" if len(df) > 1 else "Task 2")
    todo_checkbox3.config(text=f"Task 3 : {' '.join(df.values[-3])}" if len(df) > 2 else "Task 3")
    todo_checkbox4.config(text=f"Task 4 : {' '.join(df.values[-4])}" if len(df) > 3 else "Task 4")
    todo_checkbox5.config(text=f"Task 5 : {' '.join(df.values[-5])}" if len(df) > 4 else "Task 5")
    todo_checkbox6.config(text=f"Task 6 : {' '.join(df.values[-6])}" if len(df) > 5 else "Task 6")
    todo_checkbox7.config(text=f"Task 7 : {' '.join(df.values[-7])}" if len(df) > 6 else "Task 7")
    todo_checkbox8.config(text=f"Task 8 : {' '.join(df.values[-8])}" if len(df) > 7 else "Task 8")
    todo_checkbox9.config(text=f"Task 9 : {' '.join(df.values[-9])}" if len(df) > 8 else "Task 9")
    todo_checkbox10.config(text=f"Task 10 : {' '.join(df.values[-10])}" if len(df) > 9 else "Task 10")
    todo_checkbox11.config(text=f"Task 11 : {' '.join(df.values[-11])}" if len(df) > 10 else "Task 11")
    todo_checkbox12.config(text=f"Task 12 : {' '.join(df.values[-12])}" if len(df) > 11 else "Task 12")

pop_lastone_button=Button(todo_page, text="Delete", font=(font_name, 18, "bold"), bg=button_color, fg="white", activebackground=button_color, activeforeground="white", bd=3, padx=22, pady=7, cursor="hand2", command=delete)
pop_lastone_button.place(x=820, y=120)

up_label1=Label(todo_page, text="Add a task:", font=(font_name, 14, "bold"), fg=text_color, bg=bg_color)
up_label1.place(x=50, y=50)

up_label2=Label(todo_page, text="| Task                                                                                     |  Date                             |  Start Time - Finish Time", font=(font_name, 12), fg=text_color, bg=bg_color)
up_label2.place(x=50, y=90)

first=Entry(todo_page, bg=box_color, fg=text_color)
first.place(x=50, y=120, height=30, width=380)
second=Entry(todo_page, bg=box_color, fg=text_color)
second.place(x=440, y=120, height=30, width=150)
second.insert(0, date_label.cget("text"))
third=Entry(todo_page, bg=box_color, fg=text_color)
third.place(x=600, y=120, height=30, width=80)
third.insert(0, "00:00")
forth=Entry(todo_page, bg=box_color, fg=text_color)
forth.insert(0, "00:00")
forth.place(x=690, y=120, height=30, width=80)

save_button=Button(todo_page, text="Save", font=(font_name, 18, "bold"), bg=button_color, fg="white",
                   activebackground=button_color, activeforeground="white", bd=3,
                   padx=30, pady=7, cursor="hand2", command=save)
save_button.place(x=820, y=50)

todo_farme=Frame(todo_page, bg=box_color, width=900, height=380)
todo_farme.place(x=50, y=190)

todo_checkbox1=Checkbutton(todo_farme, text="Task 1", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox1.place(x=20, y=10)
todo_checkbox2=Checkbutton(todo_farme, text="Task 2", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox2.place(x=20, y=40)
todo_checkbox3=Checkbutton(todo_farme, text="Task 3", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox3.place(x=20, y=70)
todo_checkbox4=Checkbutton(todo_farme, text="Task 4", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox4.place(x=20, y=100)
todo_checkbox5=Checkbutton(todo_farme, text="Task 5", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox5.place(x=20, y=130)
todo_checkbox6=Checkbutton(todo_farme, text="Task 6", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox6.place(x=20, y=160)
todo_checkbox7=Checkbutton(todo_farme, text="Task 7", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox7.place(x=20, y=190)
todo_checkbox8=Checkbutton(todo_farme, text="Task 8", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox8.place(x=20, y=220)
todo_checkbox9=Checkbutton(todo_farme, text="Task 9", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox9.place(x=20, y=250)
todo_checkbox10=Checkbutton(todo_farme, text="Task 10", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox10.place(x=20, y=280)
todo_checkbox11=Checkbutton(todo_farme, text="Task 11", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox11.place(x=20, y=310)
todo_checkbox12=Checkbutton(todo_farme, text="Task 12", variable=IntVar(), font=(font_name, 14), bg=box_color, fg=text_color, activebackground=box_color, activeforeground=text_color)
todo_checkbox12.place(x=20, y=340)


#themes_page

themes={
    "Light Pink": {"bg":"#FFEFF5", "button":"#E8608F", "box":"white",   "text":"#2B2B33"},
    "Light Blue": {"bg":"#EAF4FF", "button":"#4A90D9", "box":"white",   "text":"#23303F"},
    "Dark Pink":  {"bg":"#2A1F26", "button":"#E8608F", "box":"#3B2A34", "text":"#F7E6EE"},
    "Dark Blue":  {"bg":"#1B2430", "button":"#3F7FC7", "box":"#2A3646", "text":"#E6EEF7"},
}
swatch_buttons=[]   

def recolor(widget, back_map, front_map):

    if widget not in swatch_buttons:
        for option in ("bg", "activebackground", "selectcolor"):
            try:
                value=str(widget.cget(option)).lower()
                if value in back_map:
                    widget[option]=back_map[value]
            except TclError:
                pass
        for option in ("fg", "activeforeground"):
            try:
                value=str(widget.cget(option)).lower()
                if value in front_map:
                    widget[option]=front_map[value]
            except TclError:
                pass
    for child in widget.winfo_children():
        recolor(child, back_map, front_map)

def change_theme(name):
    global bg_color, button_color, nav_color, text_color, box_color
    new=themes[name]
    back_map={bg_color.lower():new["bg"], button_color.lower():new["button"], nav_color.lower():new["box"], box_color.lower():new["box"]}
    front_map={text_color.lower():new["text"], button_color.lower():new["button"]}
    bg_color=new["bg"]
    button_color=new["button"]
    nav_color=new["box"]
    box_color=new["box"]
    text_color=new["text"]
    recolor(root, back_map, front_map)
    diary_text.config(insertbackground=text_color)
    for entry in (first, second, third, forth, minutes_entry):
        entry.config(insertbackground=text_color)
    current_theme_label.config(text="Current theme: "+name)

Label(themes_page, text="Themes", font=(font_name, 32, "bold"),
      fg=text_color, bg=bg_color).pack(pady=20)

Label(themes_page, text="Light", font=(font_name, 22, "bold"), fg=text_color, bg=bg_color).place(x=100, y=120)
Label(themes_page, text="Dark", font=(font_name, 22, "bold"), fg=text_color, bg=bg_color).place(x=560, y=120)

positions={"Light Pink":(100, 180), "Light Blue":(290, 180), "Dark Pink":(560, 180), "Dark Blue":(750, 180)}
for name in positions:
    colors=themes[name]
    swatch=Button(themes_page, text=name, font=(font_name, 14, "bold"), bg=colors["bg"], fg=colors["button"], activebackground=colors["bg"], activeforeground=colors["button"], bd=4, width=10, pady=30, cursor="hand2", command=lambda n=name: change_theme(n))
    swatch.place(x=positions[name][0], y=positions[name][1])
    swatch_buttons.append(swatch)

current_theme_label=Label(themes_page, text="Current theme: Light Pink", font=(font_name, 14), fg=button_color, bg=bg_color)
current_theme_label.place(x=100, y=380)

dog2=PhotoImage(file=r"image\\dog2.png")
dog_label2=Label(themes_page, image=dog2, bg=bg_color)
dog_label2.place(x=750, y=340)


go_home()
root.mainloop()