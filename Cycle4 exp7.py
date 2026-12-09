def fact(n):
    f=1
    for i in range(1,n+1):
        f=f*i
    return f
n=int(input("Enter the number of terms:"))
s=0
for i in range(1,n+1):
    s=s+(i**i)/fact(i)
print("Sum of the series:",round(s,4))