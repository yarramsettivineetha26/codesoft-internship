import random
print("password generator")
print("choose password type:")
print("1. lowercase only")
print("2.uppercase only")
print("3.mixed case(lower+upper)")
print("4.strong (lower + upper + numbers + symbols)")
choice = int(input("enter your choice(1-4)"))
length=int(input("enter password length:"))
lower="abcdefghijklmnopqrstuvwxyz"
upper="ABCDEFGHIJKLMNOPQRSTUVWXYZ" 
numbers="0123456789"
symbols="!@#$%^&*()"
if choice == 1:
    chars = lower
elif choice == 2:
    chars = upper
elif choice == 3:
    chars = lower + upper
elif choice == 4:
    chars = lower + upper + numbers + symbols
else:
    print("Invalid choice")
    exit()
password="".join(random.choice(chars) for _ in range(length))
print("generated password:",password)