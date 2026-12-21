def gen(n):
    for i in range (n):
        yield i

x=gen(10)
# x will return a generator object  to extract the value we use next()
print(x)
print(next(x))   
print(next(x))   
print(next(x))   
print(next(x))   
print(next(x))   
print(next(x))   

