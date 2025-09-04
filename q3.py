# Write a python program to create 2 objects of the user class and assign different
# values.


class user:

    def __init__(self,Name):
        self.Name=Name

    def Greet_user(self):
        print (f"{self.Name} Nice to meet you")

user1=user("Abhishek")
user2=user("Nikee")

user1.Greet_user()
user2.Greet_user()