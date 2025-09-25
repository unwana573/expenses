#  DATA STRUCTURE: basically means of arranging data and manipultaing data

#  TYPES OF DATA STRUC also known as data types
# CRUD (C-create, R-read, U-update, D-delete)
# 1. list
# 2. tuple
# 3. dictionary
# 4. set
# 5. str

# LIST DATA STRUCTURE

# list is a mutable, odered, collection of items, seperated by commas, enclosed in a square bracket. The data in a list can be of any datatype 

names = ["oluchi", "Godswill", "unwana", True, None, ["apple", "banana", "mango"]]

empty_list = []

# CRUD (C-create, R-read, U-update, D-delete)

# adding items to list
# list_name.append(new_value)
# names.append("henry")

# adding to the front of the list
# names.insert(0, "diego")

# retriving item from a list
# list_name[index]
# list_name[start_index:end_index+1]

# print (names[0:4])

# updating item in a list
# list_name[index] = new_value
# names[0] = "laughter"
# print(names)

# Deleting item from a list
# del list_name[index]

# del name[0]
# print (names)

#  FUNCTION:
# sum()
# min()
# max()
# len()

# num = [2,2,4,353,46,4636]
# summation = function(num)

# LIST METHODS/FUNCTION

# list_name.method_name()


# TUPLE DATA STRUCTURE

# Tuple is an immutable, odered, collection of items, seperated by commas, enclosed in a square parenthese. The data in a tuple can be of any datatype

# tuple_names = ("oluchi", "Godswill", "unwana", True, None, ["apple", "banana", "mango"])

# retriving item from a list
# list_name[index]
# list_name[start_index:end_index+1]

# inner_list = tuple_names[7]
# print(inner_list)

# DICTIONARY DATA STRUCTURE

# DIC is an mutable, unodered, collection of items a key value pairs, seperated by commas, enclosed in a square curly braces. The key is usually an immutable datatype e.g: str, tuple, etc
# the value can be of any data type
# does not support repetiton of keys

# name = ("key1":1, "key2":1.5, "key3":True, "key4":[1,,2,3], "key5":{"sbsdb": "sgdb"})

# CRUD (C-create, R-read, U-update, D-delete)

# adding items to Dict
# dict_name[new_key] = new_value
# names.append("henry")

# updating
# dict_name[key] = new_value

# retriving item from a list
# dict_name[key]

# Deleting item
# del dic_name{key}


#  play_again = input("Do you want to play again? (yes/no): ").lower()
#     if play_again != "yes":
#         print("Thanks for playing! Goodbye 👋")
#         break 