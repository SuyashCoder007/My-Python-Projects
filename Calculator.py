imput1 = int(input("Enter a number: "))
imput2 = int(input("Enter one more number: "))
opinion = int(input("""Which operation do you want to carry out with these two numbers:
a) Addition (Enter 1)
b) Subtraction (Enter 2)
c) Multiplication (Enter 3)
d) Division (Enter 4)
e) Square of the first number (Enter 5)
f) Cube of the first number (Enter 6)
g) Multiply the first number for a specific number of times (Enter 7)
h) Multiply the second number for a specific number of times (Enter 8)
i) Comparision (Enter 9)
j) Square of the second number (Enter 10)
h) Cube of the second number (Enter 11)
Your operation here: """))
if opinion == 1:
    print(f"The sum of the above two numbers is: {imput1 + imput2}")
elif opinion == 2:
    print(f"The difference of the above two numbers is: {imput1 - imput2}")    
elif opinion == 3:
    print(f"The product of the above two numbers is: {imput1 * imput2}")
elif opinion == 4:
    print(f"The quotient of the above two numbers is: {imput1 / imput2}")
    print(f"The quotient, after removing the decimal points, is: {imput1 // imput2}")
    print(f"The remainder is: {imput1 % imput2}")
elif opinion == 5:
    print(f"The square of the above number is: {imput1 ** 2}")
elif opinion == 6:
    print(f"The square of the above number is: {imput2 ** 2}")
elif opinion == 7:
    print(f"The cube of the above number is: {imput1 ** 3}")
elif opinion == 8:
    print(f"The cube of the above number is: {imput2 ** 3}")
elif opinion == 9:
    spec1 = int(input("How many times do you want to multiply the number: "))
    print(f"The product is: {imput1 ** spec1}")
elif opinion == 10:
    spec2 = int(input("How many times do you want to multiply the number: "))
    print(f"The product is: {imput2 ** spec2}")
elif opinion == 11:
    if imput1 > imput2:
        print(f"The first number is greater than the second number.")
    elif imput1 < imput2:
        print("The second number is greater than the first number.")
    else:
        print("Both the numbers are equal.")
else:
    raise ValueError("You have entered the wrong operation name!")
