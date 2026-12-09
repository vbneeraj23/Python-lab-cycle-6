def add(*args):
    """Returns the sum of any number of integer arguments."""
    total=0
    for i in args:
        total=total+i
    return total
nums=list(map(int,input("Enter the numbers:").split()))
print("Sum:",add(*nums))
print("Docstring:",add.__doc__)