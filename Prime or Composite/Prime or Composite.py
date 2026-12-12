num = int(input("Enter number: "))
p = True
if num <= 0:
    p = False
else:
    for i in range(2, num):
        if num % i == 0:
            p = False
            break

if p == True:
    print("Number is prime")
else:
    print("Number is composite")
