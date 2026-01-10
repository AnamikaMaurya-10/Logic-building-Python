x=int(input("Enter a Number:"))
first_integer=x//100
a= x%100
second_integer=a//10
third_integer=a%10
if second_integer>first_integer and second_integer>third_integer:
    print("Largest")
elif second_integer<first_integer and second_integer<third_integer:
    print("Smallest")
else:
    print("Neither")