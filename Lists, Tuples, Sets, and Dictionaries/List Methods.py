#To add an item at the end of a list
birds = ["Pigeon", "Crow", "Peacock", "Sparrow", "Ostrich", "Penguin", "Kingfisher", "Duck", "Hen", "Goose", "Swan", "Emu"]
birds.append("Eagle")
print(birds)
#To sort items of a list in an ascending order
num = [100, 34, 99, 89, 4556, 69]
num.sort()
print(num)
#To sort items in descending order
amials = ["Lion", "Tiger"]
amials.sort(reverse = True)
print(amials)
#To print all the objects of a list in reverse
birds.reverse()
print(birds)
#To print the index of the first occurences of an object
print(num.index(4556))
#To count the number of occurences of an object
print(amials.count("Lion"))
#To copy the contents of a list into another list so the original list won't be harmed when the new list is being changed
num1 = [1, 9, 89, 97, 45]
num2 = num1.copy()
num2 = 0
print(num1)
print(num2)
#To insert more objects in a list on am particular index
amials.insert(3, "Cheetah")
print(amials)
#To join the contents of a list to the end of another list
animals = ["Monkey", "Chimapanzee", "Cow", "Cat", "Dog", "Snake"]
amials.extend(animals)
print(amials)
#To concatenate two lists
num3 = num + num1
print(num3)
