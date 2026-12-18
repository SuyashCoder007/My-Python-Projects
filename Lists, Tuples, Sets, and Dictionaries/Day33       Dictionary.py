#Making and understanding a dictionary
#Dictinaries are ordered, from Python version '3.7'. Before that, dictionaries were unordered.
dic = {
    "Suyash": "Great man",
    "Spoon": "Non-living thing"
    }
print(type(dic))
print(dic)
#Ways to access dictionary items
#Way 1(It throws an error if the key is not in the dictionary:
info = {"Name": "Suyash", "Class": 6, "Roll number": 1}
print(info['Name'])
#Way 2(It prints 'None' if the key is not in the dictionary:
print(info.get('Class'))
#Acessing multiple values
#Way 1:
print(info.keys())
#Way 2(iterates all the values and shows only the value of each key):
for key in info:
    print(info[key])
#To print only the values of dictionaries
print(info.values())
#To print key-values by iterating
############for key, value in info:
############    print(f"The value corresponding to the key {key}is {value}.") #This is not happening.
#To print key-value pairs using print
dic1 = {"Suyash": "Kumar Singh", "Shivaansh": "Shekhar Tripathi", "Viraj": "Singh", "Yash": "Raj"}
print(dic1.items())
