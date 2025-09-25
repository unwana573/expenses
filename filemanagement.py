# FILE MANAGMENT

# pathlid and os
# from pathlid import path
# import os

# opening and closing files, context manager
# file = open('file path')
# text = file.read()
# print(text)
# file.close

# with open('Fhenix python class.docx', 'r') as f:
    # print(f.read)

# ABSOLUTE PATH & RELATIVE PATH

# JSON
# handling json object
# import json

# with open('db.json') as f:
#     data = json.load(f)
#     print(data)

# data = json.loads(json_string)
# print(type(data))  

# name = input()

# with open('guest.txt', 'a') as f:
#     f.write(name)
#     # print(name.write)

import os

# os.mkdir("guests")
# os.mkdir("guests")


def document_guest():
    name = input("whats your name")
    if ',' in name:
        name = name.split(',') # split the str
    with open('guests\diego.txt', 'x') as f:
        f.write(f"f\n{name}")

list
document_guest()