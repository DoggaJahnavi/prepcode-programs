class Student:
    def __init__(self,name):
        self.name=name
    def greet (self):
        print(f"hello,{self.name}")
s1=Student("dogga")
s2=Student("jahnavi")
s2.greet()