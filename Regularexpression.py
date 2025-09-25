import re

# num = re.compile(r'^(?:\+234|234|0)(7[0-9]|8[0-9]|9[0-9])[0-9]+234 808 568 7780{7}$')
num = re.compile(r'^(?:\+234|234|0)(7[0-9]|8[0-9]|9[0-9])[0-9]+234 808 568 7780{7}$')


def is_nigerian_number() :
    phone_number = str(input("Input your no according to your country"))

    if num.match(phone_number):
        print("well done") 
    else: 
        print("Do the right thing") 
        return 

is_nigerian_number()