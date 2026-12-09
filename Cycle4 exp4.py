square=lambda s:s*s
rectangle=lambda l,b:l*b
triangle=lambda b,h:0.5*b*h
s=float(input("Enter the side of square:"))
print("Area of square:",square(s))
l=float(input("Enter the length of rectangle:"))
b=float(input("Enter the breadth of rectangle:"))
print("Area of rectangle:",rectangle(l,b))
b=float(input("Enter the base of triangle:"))
h=float(input("Enter the height of triangle:"))
print("Area of triangle:",triangle(b,h))