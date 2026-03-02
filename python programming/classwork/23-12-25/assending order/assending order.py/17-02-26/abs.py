from abc import ABC

class Employer(ABC):   # abstract class
    def salary(self): #abstract method
        pass


class Employee1(Employer):
    def salary(self):
        return 8000    
    
class Employee2(Employer):
    def salary(self):
        return 5000   

class Employee2(Employer):
    def salary(self):
        return 6000

obj = Employee1()
print(obj.salary())
obj = Employee2()
print(obj.1salary())
obj = Employee3()
print(obj.2salart())                