x= int(input("Enter a number:"))
y= x//2
is_perfect=False
i=0
if x<0:
    print("Enter a positive number")
else:
    while i*i<=x:
        if i*i==x:
            is_perfect=True
            break
        i+=1
    if is_perfect:
        print("Perfect Square")
    else:
        print("Is not a perfect square")
           