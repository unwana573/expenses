# # # ITERABLE
# # 
# a = [1, 2, 4, 5] 
# print(type(a))

# check = iter(a)    
# print(next(check))

# for i in check:
#     print(i)  

# # # GENERATORS
# def reverse(data):
#     # for index in range(len(data)-1, -1, -1):

#     for index in range(len(data)):
#         yield data[index]

# for char in reverse('golf'):
#     print(char)

data = (1, 2, 3, 4)
print(data)