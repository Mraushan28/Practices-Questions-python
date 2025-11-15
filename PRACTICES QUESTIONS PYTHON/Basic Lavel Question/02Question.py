#Q- Write a program to check whether a given number is prime or not.

user = int(input("Enter the number: "))
if user <= 1:
    print("Not a prime number ")
else:
    is_prime = True
    for i in range(2,int(user**0.5)+1):
        if user % i == 0:
            is_prime = False
            break
    if is_prime:
        print("prime number")
    else:
        print("Not a prime Number")




