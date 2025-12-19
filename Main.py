#--Importing all the packages--
from tkinter import ttk
from tkinter import messagebox
from plyer import notification
from sys import platform
from tkcalendar import DateEntry
import json
import time
import tkinter

#---All the user-defined functions---
#--Used to notify the user or notifications function--
def notify(title, message,appname, time):
    notification.notify(
        title = title,
        message = message,
        app_name = appname,
        app_icon = None,
        timeout = time)
#--Adds records to the table--
def add(text, val1,val2):
    if (f'{time_first_digit.get()}:{time_second_digit.get()}' > time.strftime("%H:%M") and time_date.get() <= time.strftime("%#m/%#d/%y") or 
    f'{time_first_digit.get()}:{time_second_digit.get()}' < time.strftime("%H:%M") and time_date.get() < time.strftime("%#m/%#d/%y") ):
        if task_entry.get() and time_first_digit.get() and time_second_digit.get():
            with open('tasks_data.json', 'r') as file:
                contents = json.load(file)
            contents['data'].append({'status':'Not complete', 'task name':task_entry.get(),'date':time_date.get(), 'time':f'{time_first_digit.get()}:{time_second_digit.get()}'})
            data = json.dumps(contents, indent = 4)
            with open('tasks_data.json', 'w') as file:
                file.write(data)
            table.insert(parent= "", 
            index = "end", 
            iid =len(table.get_children()) + 1,
            text = text, 
            values = (val1, val2,time_date.get(),(f'{time_first_digit.get()}:{time_second_digit.get()}'))
            )
        else:
            messagebox.showwarning("Warning: Some Fields are not answered", "All the fields are required to be answered")
    else:
        messagebox.showerror("Error: Time inputted is invalid", "You cannot schedule a task in the past or present time\nNote: This is military time")
#---A two in one delete function---
#--if the deleteall is true, it will delete all the records in the table--
#--if it is not true, then it will only delete one record or the selected record--
def delete(deleteall):
    if deleteall:
        if len(table.get_children()) == 0:
            messagebox.showinfo("Unable to delete", "There are no records in the table")
        else:
            answer = messagebox.askyesno("Clear Table", "Are you sure you want to delete all of the tasks in the table?")
            if answer:
                with open('tasks_data.json', 'r') as file:
                    contents = json.load(file)
                contents['data'] = []
                contents = json.dumps(contents, indent= 4)
                with open('tasks_data.json', 'w') as file:
                    file.write(contents)
                for record in table.get_children():
                    table.delete(record)
            else:
                pass
    else:
        if len(table.selection()) == 0:
            messagebox.showerror("Error: Unable to delete", "Nothing was selected")
        else:
            answer = messagebox.askyesno("Delete task", "Are you sure you want to delete this task?")
            if answer:
                with open('tasks_data.json', 'r') as file:
                    contents = json.load(file)
                contents['data'].pop(int(table.selection()[0])-1)
                data = json.dumps(contents, indent = 4)
                with open('tasks_data.json', 'w') as file:
                    file.write(data)
                table.delete(table.selection())
            else:
                pass
#--Edits a record-
def edit():
    if len(table.selection()) == 0:
        messagebox.showerror("Error: Unable to edit", "Nothing was selected")
    else:
        answer = messagebox.askyesno("Edit task", "Are you sure you want to edit this task?")
        if answer:
            with open('tasks_data.json', 'r') as file:
                contents = json.load(file)
            contents['data'][int(table.selection()[0])-1] = ({'status':'Not complete', 'task name':task_entry.get(),'date':time_date.get(), 'time':f'{time_first_digit.get()}:{time_second_digit.get()}'})
            data = json.dumps(contents, indent = 4)
            with open('tasks_data.json', 'w') as file:
                file.write(data)
            table.item(table.selection(), values = ("Not complete", task_entry.get(), time_date.get(),(f'{time_first_digit.get()}:{time_second_digit.get()}')))
        else:
            pass
#----Updates the table if something is overdue and updates the progressbar. It also uses the notify function to notify the user----
def update():
    count_com = 0
    count_in = 0
    for record in table.get_children():
        item = table.item(record, 'values')
        if item[0] == 'Not complete' and item[3] <= time.strftime("%H:%M") and item[2] <= time.strftime("%#m/%#d/%y"):
            with open('tasks_data.json', 'r') as file:
                contents = json.load(file)
            contents['data'][int(record[0]) -1] = ({'status':'OVERDUE', 'task name':item[1], 'date':item[2], 'time':item[3]})
            data = json.dumps(contents, indent = 4)
            with open('tasks_data.json', 'w') as file:
                file.write(data)
            table.item(record, values = ("OVERDUE", item[1], item[2], item[3]))
            notify("Incoming tasks", f'{item[1]} needs to be completed', "To do lists", 10)
        if item[0] == 'complete':
            count_com += 1
        if item[0] == 'Not complete':
            count_in += 1
    if count_com == 0:
        progress['value'] = 0
        progress_label.config(text = "0%")
    else:
        progress['value'] = (count_com/len(table.get_children())) * 100
        progress_label.config(text = f'{int((count_com/len(table.get_children())) * 100)}%')
    main.after(1, update)
#--Completes the selected task or record--
def complete():
    item = list(table.item(table.selection(), 'values'))
    if len(item) == 0:
        messagebox.showwarning("Warning: Unable to complete task", "Nothing was selected")
    else:
        with open('tasks_data.json', 'r') as file:
            contents = json.load(file)
        contents['data'][int(table.selection()[0])-1] = ({'status':'complete', 'task name':item[1],'date':item[2], 'time':item[3]})
        data = json.dumps(contents, indent = 4)
        with open('tasks_data.json', 'w') as file:
            file.write(data)
        table.item(table.selection(), values = ("complete", item[1],item[2], item[3]))
#---window widget---
main = tkinter.Tk()
main.geometry("830x550")
main.resizable(False, False)
main.title("To do list")
#-styles-
if "mac" in platform:
    ttk.Style().theme_use('agua')
else:
    ttk.Style().theme_use('xpnative')
title = ttk.Label(main, text = "To do list", font = ("Arial", "20", "bold"), background = "light grey", width = 50,  anchor= "center")
title.pack()
#--task widgets--
task_entry = ttk.Entry(main, width = 60, justify = "center")
task_entry.place(x = 50, y = 70)
task_label = ttk.Label(main, text = "Enter a task", font = ("Arial", "10"), width = 53,  anchor= "center")
task_label.place(x = 50, y = 50)
#--buttons--
add_button = ttk.Button(main, text = "Add task", command = lambda:add("", "Not complete", task_entry.get()))
add_button.place(x = 50, y = 100)
remove_button = ttk.Button(main, text = "Remove task", command = lambda:delete(False))
remove_button.place(x = 150, y = 100)
edit_button = ttk.Button(main, text  = "Edit task", command = lambda:edit())
edit_button.place(x = 250, y = 100,)
delete_all_button = ttk.Button(main, text = "Delete all", command = lambda:delete(True))
delete_all_button.place(x = 350, y = 100)
complete_button = ttk.Button(main, text = "✅ Mark as complete", command = lambda:complete())
complete_button.place(x = 50, y = 155)
complete_label = ttk.Label(main, text = "*Click a task in the record, then press complete! Alternatively you may press edit or remove!", font = ("Arial", "9"))
complete_label.place(x = 50, y = 182)

#--time widgets--
time_label = ttk.Label(main, text = "Remind me at..", font = ("Arial", "12"))
time_label.place(x = 550, y = 50)
time_date = DateEntry(main, width=25, year=int(time.strftime("%Y")), month=int(time.strftime("%m")), day=int(time.strftime("%d")), background='grey', foreground='white', state = "readonly")
time_date.place(x =520, y = 70)
time_first_digit = ttk.Spinbox(main, font = ("Arial", "10"), width = 2, from_ = 0, to = 23, wrap = True,  format = "%02.0f")
time_first_digit.place(x = 550, y = 100)
time_second_digit = ttk.Spinbox(main, font = ("Arial", "10"), width = 2, from_ = 0, to = 59, wrap = True, format = "%02.0f")
time_second_digit.place(x = 600, y = 100)
time_first_digit.insert(0, time.strftime("%H"))
time_second_digit.insert(0, time.strftime("%M"))
time_first_digit.config(state = "readonly")
time_second_digit.config(state = "readonly")
#--tree--
scroll = ttk.Scrollbar(main)
scroll.place(x = 800, y = 200, width = 20, height = 232)
table = ttk.Treeview(main, yscrollcommand= scroll.set)
scroll.config(command = table.yview)
table['columns'] = ("Status", "Task Name","Date", "Time")
table.column("#0", width = 0, minwidth = 0)
table.column("Status", anchor = "center", width = 150, minwidth = 130)
table.column("Task Name", anchor = "center", width = 420, minwidth = 200)
table.column("Date", anchor = "center", width = 90, minwidth = 160)
table.column("Time", anchor = "center", width = 90, minwidth = 160)
table.heading("#0", text = "Label")
table.heading("Status", text = "Status")
table.heading("Task Name", text = "Task Name")
table.heading("Date", text = "Date")
table.heading("Time", text = "Time")
table.place(x = 50, y = 200)
#--progress bar---
progress = ttk.Progressbar(main, length = 690)
progress.place(x = 110, y = 450)
progress['value'] = 0
value = progress['value']
progress_label = ttk.Label(main, text = f'{value}%', font = ("Arial", "15"))
progress_label.place(x = 50, y = 445)
#--loading the saved data or creating a new saved data--
try:
    with open('tasks_data.json', 'r') as file:
        contents = json.load(file)
    for record in contents['data']:
        table.insert(parent = "",index = 'end', iid = len(table.get_children()) + 1, values = (record['status'],record['task name'],record['date'], record['time']))
except:
    f = open('tasks_data.json', 'w+')
    f.close()
    data = {"data":[]}
    data = json.dumps(data, indent = 4)
    with open('tasks_data.json', 'w') as file:
        file.write(data)
#--mainloop--
main.after(1, update)
main.mainloop()
#Made using vscode and jupyter notebook
#Started in May 26, 2021 and finished in June 4, 2021
#V.1.1 - June 4, 2021 - added the saving system
#V.1.2 - June 16, 2021 - added the date entry again
#V.1.2.1 - December 20, 2025 - cleaned up the GUI
#Made by Anthony Gelenno l. Caliwag and Angel Eumer Crisson G. Burdeos
