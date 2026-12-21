salary={"shubham":70000,"aman":11000,"anshu":60000,"atul":10000}
# a=[5,7,8,9,23,19]
H=0
SH=0
# for i in a:
#     if i>SH and i<H:
#        SH=i
    
#     if i>H:

#         H=i

for values in salary.values():
    if values>SH and values<H:
        SH=values

    if values>H:
        SH=H
        H=values 
        
# print(H)        
# print(SH)        
    
    



print("higest",H)        
print("second",SH)        