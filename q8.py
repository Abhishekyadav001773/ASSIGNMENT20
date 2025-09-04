# WRT 7th Question, create 3 Laptop objects and add them to the list in the sorted
# order based on the ram size.


class laptop:

    def __init__(self,brand,ram,cpu,hdd):
        self.brand=brand
        self.ram=ram
        self.cpu=cpu
        self.hdd=hdd

    def  showConfig(self):
        print(f"Brand:{self.brand},Ram:{self.ram},Cpu:{self.cpu},HDD:{self.hdd}")
      
    
    def get_ram_size(self):
        # Extract numeric part from RAM string (e.g., "8GB" → 8)
        return int(self.ram.replace("GB", "").strip())

user1=laptop("Asus","8GB","Intel i5","512GB SDD")
user2=laptop("Lenvo","12GB","AMD Ryzen 7","1TB HDD")
user3=laptop("DELL","16GB","Intel i9","250GB SSD")

users=[user1,user2,user3]
sorted_laptops=sorted(users, key=lambda x: x.get_ram_size())

print ("Sorted leptops by ram (Assending order\n)")

for laptop in sorted_laptops:
    laptop.showConfig()