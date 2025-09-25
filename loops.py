# repeatition

# FOR LOOP:

# for optional_variable_name in data_structure:
    # what needs to be executed
    # what needs to be executed
    # what needs to be executed
    # what needs to be executed

# pin = "1234"
# for i in range(3):
#     user_pin = input("Enter your sim pin")
#     if user_pin == pin: 
#         print("Sim Unlock Successfully!!!")
#         break
#     else:
#         if i == 2:
#             print("Sim card blocked")  
#             print("vist the nearest umbrele")  
#         else:
#             print("Incorrect Pin!!!")

# WHILE LOOP

# while condition: 
    # what needs to be executed
    # what needs to be executed
    # what needs to be executed
    # what needs to be executed
    # what needs to be executed
    # what needs to be executed
    # what needs to be executed
    # what needs to be executed
    # optional logic to terminate the condition
username = "name"
password = "pwd123"
user = input("Enter your name")
pwd = input("Enter your pwd")

while username != user:
    print("Invalid Credential")
    print()

    user = input("Re-Enter your name")
    pwd = input("Re-Enter your pwd")

    if username == user and pwd == password:
        print("Login Successful")
    break