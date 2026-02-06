prev=0
curr=1
count=0
while count<16:
    result=prev+curr
    print(result ,end=(" "))
    prev=curr
    curr=result
    count+=1


