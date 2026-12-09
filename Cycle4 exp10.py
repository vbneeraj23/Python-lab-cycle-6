def fact(n):
    f=1
    for i in range(1,n+1):
        f=f*i
    return f
def perm(n,r):
    return fact(n)//fact(n-r)
def comb(n,r):
    return fact(n)//(fact(r)*fact(n-r))
n=int(input("Enter n:"))
r=int(input("Enter r:"))
print("Permutation p(n,r):",perm(n,r))
print("Combination c(n,r):",comb(n,r))