a=int(input())
b=int(input())
try:
    if b==0:
        raise Exception("Exception caught")
except Exception as e:
    print(e)
else:
    print(a/b)
    
