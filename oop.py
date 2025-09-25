# Oobject  Oriented programming

# Scenario
#-- we want  to design a simple program to store the details of students, courses and teachers. we also want to be able yo answer question like:
# ---How many courses is a student taking?
# ----who is teaching which course?
# -----list all student in a courses?

# functional OOp
# -class and instances
# --methods
# --instance and class attribute
# ---concepts in OOP

x = 59
y = 10


class numbers():
    multiplier = 5
    def __init_(self, x, y):
        self.x = x
        self.y = y
        return x + y

    def add(self):
        return self.x + self.y

    def multiply(cls, a):
        return a

    def subtract(x, y):
        return x - y


def is_palindrome(word):
    word_list = list(word)
    word_copy = word_list.copy()
    word_list.reverse

    if word_copy == word_list :
        print(f"{word} is a palindromwe")
    else:
        print(f"{word} is not a palindromwe")  