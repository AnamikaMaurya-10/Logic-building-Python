x=int(input("Enter a 3 digit integer:"))
first_integer=x//100
a= x%100
second_integer=a//10
third_intger=a%10
if first_integer==second_integer or second_integer==third_intger:
    print("Digits are not distinct")
else:
        print("Digits are distinct")
