"GCD of 2 numbers using iterations"

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

a , b = abs(a) , abs(b)
while b!=0:
    r = a%b
    a=b
    b=r
print("GCD: ", a)
