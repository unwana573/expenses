## VIRTUAL ENVIRONMENT 
# its a way to isolate dependecies in python

# creating a virtual environment
# venu, poetry, pipenv
# python -m venv my_env

# activate virtual environment
# my_env\Scripts\activate.bat 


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

def view_task():
    
    return


def menu_handling(file_path):
    activity = True
    while activity == True:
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
            pass
        elif activity == 3:
            pass
        elif activity == 4:
            pass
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