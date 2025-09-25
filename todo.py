# # from hashlib import new
# import os, json

# username = input("Enter your name: ")
# filename = f"{username}_todo.json"
# task = {"pending": [], "completed": []}


# # long method 
# json_string = json.dumps(task, indent=4)
# with open(filename, "w") as f:
#     f.write(json_string)

# """
# SHORTCUT TO DUMP
# with open(filename, "w") as f:
#     json.dump(task, f, indent=4)
# """ 

# def main(path):
#     def load_task(path):
#         if os.path.exists(path):
#             try:
#                 with open(path, "r", encoding="utf-8") as f:
#                     data = json.load(f)
#                 # basic shape check
#                 if not isinstance(data, dict):
#                     raise ValueError
#                 data.setdefault("pending", [])
#                 data.setdefault("completed", [])
#                 return {"pending": list(data["pending"]), "completed": list(data["completed"])}
#             except Exception:
#                 print("Your file was corrupt or unreadable. Starting fresh.")
#         return {"pending": [], "completed": []}
#     tasks = load_task()

#     def new_task():
#         new = input("Add new task: ")
#         if not new:
#             print("No task entered.")
#             return
#         tasks["pending"].append(new)
#         print(f"Added: {new}")

#     while True :
#         print("Enter your options: ")
#         print("1. Add new task")
#         print("2. Display pending and completed tasks")
#         print("3. Ask which tasks to mark as complete")
#         print("4. Ask which tasks to delete")
#         choice = input("Enter your option: ")
#         if (choice == "1") :
#             new_task() 
#         break


# main()

# Project 2: Personal Todo List Manager
#add, delete, view, mark as completed
# 1. ask user for their name
# 2. check if user already exists 
# if 2 is True. take existing user to menu
# if 2 is False, create a new file, take to the menuu

#menu selection
# add - simply add to pending task in file
# delete - pending task
#view - both pending and completed
#mark as completed - pick pending task and move to completed ;ist in file

#pending and completted tasks

#folder for storing uusers and tasks exiists
import os
import json


def add_task(file_path):
    #read pending tasks for existing users and add new taskto the list
    #add new task for new users
    #existing users
    task = input('Please input your task')
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            data = json.load(f)
        pending_tasks = data['pending']
        new_val_index = len(pending_tasks.values())
        pending_tasks[new_val_index] = task.strip()
    else:
        data = {'pending':{0:task.strip()},
                'completed':[]}
    
    with open(file_path, 'w') as f:
        data = json.dump(data, f)

def  view_tasks(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            view =json.load(f)
            # print(view)
    else:
        print("Task doesn`t exist") 
    print("\n--- Pending Tasks ---")
    if view["pending"]:
        for i, t in enumerate(view["pending"], 1):
            print(f"{i}. {t}")
    else:
        print("(none)")
    print("\n--- Completed Tasks ---")
    if view["completed"]:
        for i, t in enumerate(view["completed"], 1):
            print(f"{i}. {t}")
    else:
        print("(none)")        

def delete_task(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            view = json.load(f)
    os.PathLike()

def completed_task(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as f:
            view =json.load(f)
    if view["completed"]:
        print("completed")
        for i, task in enumerate(file_path["completed"], start=1):
            print(f"{i}. {task}")
    else:
        print("No tasks completed yet.")

def menu_handling(file_path):
    activity = True
    while activity:
        activity = input("""What would you like to do? 
            1 - Add task
            2 - View task
            3 - Delete pending task
            4 - Mark as completed
            5 - Quit
            """)
        activity = int(activity.strip())
        if activity == 1:
            add_task(file_path)
        elif activity == 2:
            view_tasks(file_path)
        elif activity == 3:
            delete_task(file_path)
        elif activity == 4:
            completed_task(file_path)
        elif activity == 5:
            activity = False
        else:
            raise ValueError("Select only values from the menu")

    

def main():
    if not os.path.isdir('tasks_manager'):
        os.mkdir('tasks_manager')
    name = input("What is your name?")
    name = name.strip()
    file_path = os.path.join('tasks_manager', f"{name}.json")
    if os.path.exists(file_path):
        print("Welcome back!")
    else:
        print("Welcomne to our todo app")
    menu_handling(file_path=file_path)



if __name__ == '__main__':
    main()