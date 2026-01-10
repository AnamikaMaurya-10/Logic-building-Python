x=int(input("Enter X coordinate:"))
y=int(input("Enter Y coordinate:"))
if x>0 and y>0:
    print("1st Quadrant")
elif x<0 and y>0:
    print("2nd Quadrant")
elif x<0 and y<0:
    print("3rd Quadrant")
elif x>0 and y<0:
    print("4th Quadrant")
else:
    print("Origin")
