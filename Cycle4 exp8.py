def compare(s1,s2,n):
    if len(s1)<n or len(s2)<n:
        return False
    return s1[:n]==s2[:n]
s1=input("Enter first string:")
s2=input("Enter second string:")
n=int(input("Enter n:"))
print(compare(s1,s2,n))