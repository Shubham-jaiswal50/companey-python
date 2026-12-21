class customiter():
    def __init__(self,number):
        self.number=number

    def __iter__(self):
        return self
    def __next__(self):
        if self.number>3:
            raise StopIteration
        else:
            value = self.number
            self.number += 1
            return value

b=customiter(1) 
print(b)
iterator=b.__iter__()  
print(iterator)   
print(b.__next__())              
print(b.__next__())              
print(b.__next__())              
print(b.__next__())              
print(b.__next__())              

# def genrator(n) :
#     for i in range((n))  :
#         yield(i) 
# x= genrator(5)      
# print(x)  
# print(type(x))
# print(next(x))
# print(next(x))