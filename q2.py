# Write a python program to create a user class with a method to greet the user.

class user:

    def __init__(self, name):
        self.name=name

    def greet_user(self):
        print (f"Name:{self.name} Welcome to Python programming")
       

user1=user("Abhishek yadav")
user1.greet_user()
