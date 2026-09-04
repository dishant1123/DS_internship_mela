"""
inheritance  : 

"""
"""class student : 
    def __init__(self,name,age) :
        self.name =name
        self.age =age

class teacher(student) :
    def __init__(self,name,age,t_name,salary) :
        self.t_name =t_name
        self.salary =salary
        student.__init__(self,name,age)
    
    def display(self) :
        print(f"name is {self.name} and age is {self.age} and teacher name is {self.t_name} and salary is {self.salary}")
        
t=teacher("dhruv",23,"yug",90000)
t.display()
"""

# types : 

"""
1. single inheritance :  only one parent class

    class a 
    class b(a)
2. multiple inheritance   vs  multi level 

    class a                   class a       class emp 
    class b                   class b(a)    class  managaer(emp)
    class c(a,b)              class c(b)    class CEO(manager)

3. hirarchical inheritance :  multiple parent class

    class a 
    class b(a)
    class c(a)
    class d(a)
    
4. hybrid inheritance : combination of one  or more than  one 
    class a 
    class b(a)
    class c(a)
    class d(b,c)

"""

# ploymorphism : many forms same  function name different  args. 

"""
1. method overriding :
    class animal :
        def sound(self)
        
    class cat(animal) :
        def sound(self) :
    
    class dog(animal) :
        def sound(self) :
    
    
2. method overloading :
    class maths : 
        def add(self,a,b):
            return a+b
        def add(self,a):
            return a
        def add(self,a,b,c):
            return a+b+c
    m =maths()   ----> 1 args ----> 2  3 args -----> last   2 args ---->1 
"""

"""class animal :
        def sound(self):
            print("animal sound mimimiccckkk")
        
class cat(animal) :
        def sound(self) :
            print("cat sound meowww")
    
class dog(animal) :
        def sound(self) :
            print("dog sound bhowwww")
            
c=cat()
c.sound()
"""

# encapsualtion : 
"""
1. get  
2. set method 
"""

# abstraction :data hiding
"""
from abc import abc -----> abstract base class 

@abstractmethod -----> decorator 
"""
from abc import ABC , abstractmethod

"""class student (ABC): 
    @abstractmethod
    def age(self):
        pass 

class teacher(student):
    def age(self):
        return 23
t=teacher()
print(t.age())
    
"""

# class method  ,static method
"""
class method  : ---->cls  , modify  using  cls
"""
"""
class student : 
    clg_name ="Sliver Oak university"

    @classmethod
    def display(cls,new_name):
        cls.clg_name =new_name
        print(f"name is {cls.clg_name}")

print(student.clg_name)
student.display("AU")
"""

# static method : function worked  

"""class maths :
    @staticmethod
    def add(a,b):
        return a+b
    
    @staticmethod
    def sub(a,b):
        return a-b

m=maths()
print(m.add(23,56))
print(m.sub(23,56))
"""

# file handling :
"""
1. read mode : exiting  file   ----> read , readline ,readlines 
2. write mode : creating  file   ----> write 
                exiting  file  ----> overwrite
                
3. append mode : creating  file   ----> append
                exiting  file  ----> last add 

"""
"""with open("prem.txt","r") as f :
    # c=f.read()
    # c=f.readline()
    c=f.readlines()
    
    print(c)

"""

"""
with open("prem.txt","w") as f :
    f.write("my best friend is dhruv.\n")
    f.write("dream to meet messi.\n")
"""

"""with open("prem.txt","a") as f :
    f.write("love pizza.\n")
    f.write("dream to work in Google.\n")
"""

# exception handling :

"""
try :  
    code 
except :
    print() 
finally :
    print()

"""

# import request : 


