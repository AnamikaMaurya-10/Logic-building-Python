x=int(input("Enter a number:"))
a=x//2000
b=x%2000
c=b//500
f=b%500
d=f//100
e= a*2000+c*500+d*100
if x==e:
    print("Amount is Valid")
    print("2000 Notes:",a)
    print("500 notes:",c)
    print("100 notes:",d)
else:
    print("Amount is Invalid")

