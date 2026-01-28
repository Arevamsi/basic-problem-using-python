'''import math

num = int(input("Enter a number: "))

if(num < 1):
    print("is not a prime number")
else:
    is_prime  = True
    for i in range(2,num):
        if(num % i == 0):
            is_prime = False
            break

    if(is_prime):
        print("is a prime number")
    else:
        print("is not a prime number")'''

num = int(input("Enter a number: "))
if(num < 1):
    print("it is not a prime number")
else:
    for i in range(2,num):
        if(num % i == 0):
            print("it is not a prime number")
            break
        
        else:
            print("it is a prime number")