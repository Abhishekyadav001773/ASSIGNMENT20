# Write a python program to init default values for user object using __init__ method.

class user:


    def __init__(self, name="rohit", age=25):
        self.name=name
        self.age=age

    def Display_info(self):
        print (f"Name:{self.name},Age{self.age}")

users=user("abhishek",23)

users.Display_info()