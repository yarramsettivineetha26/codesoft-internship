num1= float(input("enter first number:"))
num2= float(input("enter second number:"))
print("choose operation:")
print("+ - * /")
op=input("enter operation:")
if op =="+":
    print("results =", num1 + num2 )
if op =="-":
    print("results =", num1 - num2 )
if op =="*":
    print("results =", num1 * num2 )
if op =="/":
    if num2!=0:
        print("results =", num1 / num2 )
    else:
        print("cannot divide by zero")