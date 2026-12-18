tup = (1, 5, 645, 9, 43, 4, 98)
print(type(tup), tup)
print(tup[0])
print(tup[1])
print(tup[2])

#To check whether an object in a tuple or not
if 1 in tup:
    print("Yes!")
else:
    print("No!")
#To do slicing in a tuple
tup2 = tup[1:5]
print(tup2)
