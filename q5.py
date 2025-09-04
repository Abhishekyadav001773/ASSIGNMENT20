# Write a python program to create 3 user objects and find the youngest of all.
class user :

    def __init__(self,Name,Age):
        self.Name=Name
        self.Age=Age
  
    def show_info(self):
        print (f"name:{self.Name} Age:{self.Age}")

user1=user("Abhishek",23)
user2=user("Nikee",22)
user3=user("Rohit",25)

users=[user1,user2,user3]

youngest=users[0]

for user in users[1:]:
    if user.Age<youngest.Age:
        youngest=user
print ("\n youngest")
youngest.show_info()

