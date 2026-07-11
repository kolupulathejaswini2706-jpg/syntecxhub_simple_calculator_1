num1=float(input("enter the first number:"))
operator=input("enter operations(+,-,*,/):")
num2=float(input("enter the second number:"))

if operator =='+':
    result=num1+num2

elif operator=='-':
    result=num1-num2

elif operator =='*':
    result=num1*num2

elif operator =='/':
    if num2 == 0:
        print("cannot divided by zero!")
    else:
        result=num1/num2

else:
    print("invalid operator entered!")
    result=None
if result is not None:
    print(num1, operator, num2, "=", result)               