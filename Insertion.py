num=[3,5,6,4,8,9,10,7,1]
for i in range(1,len(num)):
    j=i-1
    key=num[i]
    while j>=0 and num[j]>key:
        num[j+1]=num[j]
        j-=1
        


    
    num[j+1]= key   

print(num)        
    