# *arg : it takes only  number arg 

"""def add(a,b=90) :
    return a+b 

print(add(23,56))
print(add(56))
print(add(23,45))
"""
"""
def add(*args):
    return sum(args)

print(add(23,56,78,90.56,23,80))
print(add(23,56))
print(add(23))
# print(add("dhurv","shah"))  # only  number  arg. 
"""

# **kwargs : it takes only keyword arg

"""def add(**kwargs):
    for i ,j in kwargs.items():  # items () ---> dict -----> key value 
        print(f"{i} : {j}")
        
add(name="dhurv",age=23,gender="male")
"""


# lambda : one liner function
"""
syntax : 

lambda arg : expression 
"""

# ex :1 

"""result = lambda x : len(x)
print(result("dhurv"))
print(result([12,34,55,23,56,78,90]))
print(result({"name":"dhurv","age":23,"gender":"male"}))
print(result((12,34,55,23,56,78,90)))
"""

# filter  : 

"""
l1=[1,2,3,4,5,6,7,8,9]
odd=[] 
even=[] 

for i in l1: 
    if i % 2==0 :
        even.append(i)
    else :
        odd.append(i)
        
print(odd)
print(even) 

result =list(filter(lambda x: x % 2==0 ,l1))
result =tuple(filter(lambda x: x % 2==1 ,l1))
print(result)
"""
# map :  new  list 

"""l1=[1,23,3,4,5]

result =list(map(lambda x: x * 5 ,l1))
print(result)
"""

# oops : 
"""
1. public  :  can access from anywhere
2. private :  can access from inside the class
3. protected :  can access from inside the class and from subclass

"""

# ex :1 

"""
class person :
    name ="dhruv"   # public 
    age=23
    
    def display(self,address) : # self ----> keyword  ----> access from inside the class
        print(f"name is {self.name} and age is {self.age}",address)

p=person()   # p object  ------> class  -----> person 
print("name is : ",p.name)
print("age is : ",p.age)
p.name ="yug"
p.age=24
print("name is : ",p.name)
print("age is : ",p.age)
p.display("ahm")
"""

# ex :2 

"""class person :
    name ="dhruv"   # public 
    age=23
    __salary =90000 
    
    def display(self) : # self ----> keyword  ----> access from inside the class
        self.__salary =60000 
        print(f"name is {self.name} and age is {self.age}",self.__salary)


p=person()   # p object  ------> class  -----> person
p.display()
# print(p.__salary)  # not possible bcz __ is private
"""

# ex :3 

"""class emp :
    name ="dhruv"   # public
    age =21 
    _salary =90000   # protected
    
class manager(emp):
    m_name ="yug" 
    
    def display(self) : # self ----> keyword  ----> access from inside the class
        print("name is  : ",self.name)
        print("age is  : ",self.age)
        print("_salary is  : ",self._salary)
        print("m_name is  : ",self.m_name)

m=manager()
m.display()
"""

# constructor : automatically called when object is created

"""class emp :
    def __init__(self,name,age):  # __init__  constructor ,special method
        # print("constructor called")   # default constructor
        # print("emp constructor called")
        self.name =name
        self.age =age   # parameterized constructor 
        
    def display(self) : # self ----> keyword  ----> access from inside the class
        return f"name is  : {self.name} and age is  : {self.age}"
        
e=emp("dhruv",23)
print(e.display())
"""
"""
1. inheritance  :  child class  inherit  parent class
2. polymorphism : many  forms same  function name different  args
3. encapsulation : get ,set method 
4. abstraction   :  hide  implementation    ----> from abc import ABC ----> abstract base class

"""


def add():
    yield 10 
    yield 20
    
result = add()
print(next(result))
print(next(result))

