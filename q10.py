# 10. Define a class Employee with instance object variables empid, name, salary. Write
# __init__() method in the class to initialize instance object variables. Also define
# instance methods to input fields and display field values


class Employee:

    def __init__(self,emid,name,salary):

        self.emid=None
        self.name=None
        self.salary=None

    def Input_detail(self):
        self.emid=int (input("Enter the Employee id-:"))
        self.name=input("Enter the Employee name:-")
        self.salary=float(input("Enter the Employee salary-:"))

    def get_detail(self):
        print (f"Id:{self.emid}:name:{self.name}:salary:{self.salary}")

e1=Employee(123456789,"abhishek",2000000)
e1.Input_detail()
e1.get_detail()
        

