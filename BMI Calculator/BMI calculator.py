kg = int(input("Enter your weight in kilograms: "))
ht = int(input("Enter your height in metres: "))
ht2 = ht*ht
BMI = kg/ht2
print(f"Your body mass index is: {BMI}")
print("")
print("""This is the process of calculating body mass index:
Step1: Enter your weight in kilograms and height in metres.
Process: x = 56 m
         y = 3 kg
Step2: Multiply your height by itself.
Process: z = x*x
Step3: Divide the product by the weight.
Process: BMI = y/z
""")

