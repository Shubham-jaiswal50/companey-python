class Student:

    def __new__(cls):
        print(cls)
        print("object created")
        return super().__new__(cls)
    def __init__(self):
        print(self)
        self.name="shubham"




b=Student()
print(b.name)  
      