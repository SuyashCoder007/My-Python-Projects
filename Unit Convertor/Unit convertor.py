def convert_metric(category):
    print("1. milli")
    print("2. centi")
    print("3. deci")
    print("4. base unit (metre, gram, litre)")
    print("5. deca")
    print("6. hecto")
    print("7. kilo")

    from_unit = int(input("Convert FROM (1-7): "))
    to_unit = int(input(f"Convert TO (1-7(except {from_unit})): "))
    value = float(input("Enter value: "))

    # Metric scale factors relative to base unit

    scale = [0.001, 0.01, 0.1, 1, 10, 100, 1000]

    if 1 < from_unit < 7 and 1 < to_unit < 7:
        base_value = value * scale[from_unit - 1]
        converted_value = base_value / scale[to_unit - 1]
        print(f"Converted value: {converted_value}")
    else:
        print("Invalid unit selection.")
def convert_temperature():
    print("1. Celsius to Farenheit")
    print("2. Farenheit to Celsius")
    option = int(input("Choose option: "))
    value = float(input("Enter temperature: "))
    if option == 1:
        print(f"{value}°C = {(value * 9/5) + 32}°F")
    elif option == 2:
        print(f"{value}°F = {(value - 32) * 5/9}°C")
    else:
        print("Invalid option.")
        
print("Choose conversation type: ")
print("1. Length")
print("2. Weight")
print("3. Capacity")
print("4. Temperature")
choice = int(input("Enter your choice: "))

match choice:
    case 1:
        convert_metric("Length (metre)")
    case 2:
        convert_metric("Weight (gram)")
    case 3:
        convert_metric("Capacity (litre)")
    case 4:
        convert_temperature()
    case _:
        print("Invalid choice.")
