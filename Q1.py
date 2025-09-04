# Write a python program to create a user class with 3 properties : name, age, email.


class user_class:

    def __init__(self,Name,Age,Email):
        self.Name=Name
        self.Age=Age
        self.Email=Email

    def get_info(self):
        print("User name is-:\n")
        print (f"Name: {self.Name}")
        print (f"Age: {self.Age}")
        print (f"Email: {self.Email}")

user1=user_class("Abhishek",23,"yadavabhishek@1881gmail.com")

print (user1.get_info())





