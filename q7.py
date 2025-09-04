# Write a python program to create a Laptop class with 4 attributes (brand, ram, cpu,
# hdd) and 2 methods (showConfig() to print the values, __init__() to initialize the
# values).

class laptop:

    def __init__(self,brand,ram,cpu,hdd):
        self.brand=brand
        self.ram=ram
        self.cpu=cpu
        self.hdd=hdd

    def  showConfig(self):
        print(f"Brand:{self.brand}")
        print(f"Ram:{self.ram}")
        print(f"Cpu:{self.cpu}")
        print(f"HDD:{self.hdd}")

user1=laptop("Asus","8GB","Intel i5","512GB SDD")
user2=laptop("Lenvo","12GB","AMD Ryzen 7","1TB HDD")

user1.showConfig()
print() #For spacing purpose

user2.showConfig()
        
