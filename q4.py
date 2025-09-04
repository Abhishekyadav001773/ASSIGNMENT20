# Write a python program to delete the age property of the user.


class user :

    def __init__(self,Name,Age):
        self.Name=Name
        self.Age=Age

    def remove_Age(self):
        del self.Age

    def show_infO(self):
        print (f"Name:{self.Name}")

user1=user("Abhishek",23)


user1.remove_Age()
user1.show_infO()
