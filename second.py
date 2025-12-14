x=int(input("Enter 1st side:"))
y=int(input("Enter 2nd side:"))
z=int(input("Enter 3rd side:"))
if x+y>z:
    if x==y and x==z:
        print("Equilateral")
    elif x==y or x==z:
        print("Isoscleles")
    else:
        print("Scalene")

else:
    print("It doesn't forms a traingle")