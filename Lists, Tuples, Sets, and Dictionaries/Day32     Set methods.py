#Sets in Python work similarly like in mathematics.
s1 = {1, 2, 3, 4}
s2 = {3, 6, 7}
#To combine the elements of two sets temporarily
print(s1.union(s2))
#To add the items of one set into another permanently, but keep the other set unchanged
s1.update(s2)
print(s1, s2)
print(s1)
print(s2)
#To print the values which are present in two sets
cities = {"Patna", "Mumbai", "Delhi", "Kolkata", "Chennai", "Bhopal",}
cities2 = {"Jaipur", "Udaipur", "Kolkata", "Thiruvananthapuram", "Panaji", "Patna"}
citiesintersection = cities.intersection(cities2)
print(citiesintersection)
#To make a set contain only the intersection items and remove all the other items
cities.intersection_update(cities2)
print(cities)
#To make a set contain only the items which are not "intersection items"
people = {"Shubham", "Suyash", "Ranjay"}
morepeople = {"Shubham", "Sujatha", "Viraj"}
people.symmetric_difference_update(morepeople)
print(people)
#To print the items which are not intersection items
people1 = {"Malishka", "Yash", "Shubham"}
totalpeople = morepeople.symmetric_difference(people1)
print(totalpeople)
#To print the items of a set which is present only in the first set
fruits = {"Mango", "Apple", "Banana", "Grapes", "Pineapple"}
fruits2 = {"Apple", "Berry"}
fruits3 = fruits.difference(fruits2)
print(fruits3)
#To update the set with the items that are presnt only in it
fruits.difference_update(fruits2)
print(fruits)
#Methods to manipulate sets
#To check if items of a given set are not` present in another set
fruits4 = {"Raspberry", "Berry", "Watermelon", "Tomato"}
print(fruits4.isdisjoint(fruits2))
#To check if items of a set are exactly in another set
fruits5 = {"Apple", "Berry", "Banana"}
print(fruits2.issuperset(fruits5))
#Using issubset to do the same thing above
print(fruits2.issubset(fruits5))
#To add an item in a set
fruits2.add("Hazelnut")
print(fruits2)
#To remove an item in a set.
#If the item is not in the set, it will raise an error.
fruits2.remove("Apple")
print(fruits2)
#If the item is not in the set, it won't raise an error.
fruits5.discard("Apple")
print(fruits5)
#To remove any random value from a set, and then access the removed value without adding it to the set , temporarily
indoorgames = {"Ludo", "Business", "Cards", "Charades", "Crossword", "Geografika", "Uno", "Floor is Lava"}
removedgame = indoorgames.pop()
print(indoorgames)
print(removedgame)
#To delete an entire set
num = {1, 34, 8, 45, 89, 2}
del num
#To delete all the elements of a set, but not the set
num2 = {98, 78, 4, 56, 23}
num2.clear()
#To check whether an ktem is present in a set
friends = {"Janvi", "Yash", "Viraj", 'Malishka', "Shivaansh", "Reyaansh", "Aryan", "Hardik", "Virat", "Shivang"}
if "Janvi" in friends:
    print("Janvi shouldn't be here, but she is.")
else:
    print("Janvi is not here, which is good.")
