# Function

# def add_num(num1, num2):
#     if num1 < 5 and num2 < 5:
#         return
#     else:
#         result = num1 + num2
#         return
# sum_ = add_num(3, 4) 
# print(sum_)

# function calling
# position argument

# def divide_num(num1, num2):
#     if num1 > num2:
#         result = num1 // num2
#         return result
    
# sum = add_sum(2, 5)
# print(sum)

# keyword argument

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    

# TYPES OF ERROR
# -Look before you leap
def divide_num(num1, num2):
    if isinstance(num1, float) or isinstance(num1, int): #makes sure its a specific data type
        return
    elif not isinstance(num2, float) or isinstance(num2, int):
        return
    if num1 > num2:
        result = num1 // num2
        return result

# --Easier to take permission
