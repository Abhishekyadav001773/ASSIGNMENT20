# Write a python program to create a School class and 3 instance variables and 1 class
# variable.

class school:
    collage_name="Jagannath University"

    def __init__(self,Department,Branch,ClassRoomNo):
        self.Department=Department
        self.Branch=Branch
        self.ClassRoomNo=ClassRoomNo

    def get_info(self):
        print(f"Department:{self.Department}")
        print(f"Branch:{self.Branch}")
        print(f"ClassRoomNo:{self.ClassRoomNo}")

    @classmethod
    def Get_class(cls):
        return cls.collage_name

objects=school("Engineering","ComputerScience",2002)

print (school.Get_class())
objects.get_info()
