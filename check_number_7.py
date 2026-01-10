x=int(input("Enter a digit:"))
y= str(x)
z= len(y)
a= y[z-1]
b= int(a)
if x%7==0:
    print("Multiple", end=" ")
if b==7:
    print("Last digit is 7")
