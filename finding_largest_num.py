'''l1 = [11,22,33]
print(max(l1))'''
num1 = int(input("Enter your number1:"))
num2 = int(input("Enter your number2:"))
num3 = int(input("Enter your number3:"))

if(num1 > num2 and num1 > num3):
    print(f"your number {num1} is greater.")
elif(num2 > num1 & num2 > num3):
    print(f"Your number {num2} is greater.")
else:
    print(f"your number {num3} is greater.")