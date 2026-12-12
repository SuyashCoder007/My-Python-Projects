number = int(input("Enter a number: "))
table = int(input("Enter how many times do you want the number into: "))
tt = table + 1
for i in range(1, tt):
    print(f"{number} x {i} = {number * i}")
