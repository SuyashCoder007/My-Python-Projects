l = [78,90,89]
##print(l)
##print(type(l))
##print(l[0])
##print(l[1])
##print(l[2])
##print(len(l))

#Negative and positive index.

##print(l[-3])#Negative index
##print(l[len(l)-3])#Converting into positive index
##print(l[5-3])#Converting into Positive index.
##print(l[2])#Positive index

#Checking whether an item is in a list or not.

##marks = [3, 5, 6, "Suyash", True]
##if "Suyash" in marks:
##    print("Yes, \"Suyash\" is in the list marks.")
##else:
##    print("No!")
##
##Same thing applied in strings.

##if "yash" in "Suyash":
##    print("Yes!")
##else:
##    print("No!")
    
# Jump index

##animals = ["cat", "dog", "lion", "tiger", "elephant", "cow", "hippo", "giraffe", "deer", "rhino", "monkey", "fish", "bull", "butterfly", "horse", "pig", "goat"]
##print(animals[:])
##print(animals[1:6])
##print(animals[1:6:2])

# List comprehension

lst = [i*i for i in range(4)]
print(lst)
lst = [i*i for i in range(4)if i %2 == 0]
print(lst)
