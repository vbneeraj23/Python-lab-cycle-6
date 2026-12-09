def isprime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False
    return True
n=int(input("Enter the value of n:"))
count=0
num=1
while count<n:
    num=num+1
    if isprime(num):
        count=count+1
print("Prime number at position",n,"is",num)