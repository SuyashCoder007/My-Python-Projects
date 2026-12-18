#Updating a dictionary
price = {"Tomatoes": "Rs. 150 per kg", "Chips": "Rs. 10", "Chocolate": "Rs. 1", "Milk": "Rs. 100 per litre"}
price2 = {"Sugar": "Rs. 99 per kg", "Dark fantasy": "Rs. 10"}
print("Before updating, ", price)
price.update(price2)
print("After updatimg, ", price)
#Making an empty dictionary
emptydictionary = {}
print(type(emptydictionary))#For making sure it is a dictionary
print(emptydictionary)#For printing nothing(Printing the empty dictionary)
#Clearing a dictionary
Taste = {"Bitter gourd": "Bitter", "Lemon": "Sour", "Jalebi": "Sweet"}
Taste.clear()
print(f"Here is the dictionary you have created, it will be shown if the program is not working: {Taste}")
#Removing a key-value pair item
price.pop("Sugar")
print(f"Sugar is removed: {price}")
#Removing the last key-value pair item of a dictionary
dict1 = {"Night": "Dark", "Jalebi": "Sweet",}
dict1.popitem()
print(f"Jalebi is popped: {dict1}")
#Deleting the dictionary
del dict1
print("The dictionary \"Dict1\" is deleted!")
