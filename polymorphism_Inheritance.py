class Employee:
     def __init__(self,name):
         self.name=name
     def get_details(self):
         return f"name:{self.name}"


        
class Manager(Employee):
    def __init__(self,name,department):
        super().__init__(name)
        self.department=department

    def get_details(self):
        return f"{super().get_details()},department :{self.department}"
    
    
        
        
   
class Developer(Employee):
    def __init__(self,name,language):
        super().__init__(name)
        self.language=language
    def get_details(self):
        return f"{super().get_details()},programming language :{self.language}"


emp=[Manager("kavi","HR"),Developer("Alice","python"),Manager("priya","Accounts")]
for i in emp:
    print(i.get_details())

   
    
        


