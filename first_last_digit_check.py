x=int(input("enter a 4 digit integer:"))
first_integer=x//1000
a=x%1000
b=a//100
c=a%100
d=c//10
last_integer=c%10
if first_integer==last_integer:
    print("Same digit")
else:
    print("Different digit")
