#Do while loop is a function in C, C++, Java etc.
#where the loop is programmed once, whether its true or false. After that, it will work accordingly.
#This is the code to emulate Do While loop in Python, without using Do While loop.
while True:
    number = int(input("Enter a number greater than 0: "))
    print(number)
    if not number > 0:
        break
