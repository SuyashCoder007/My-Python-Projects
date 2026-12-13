#Strings are immutable
#The upper() method converts a string to upper case.
#The lower() method converts a string to lower case.
#The strip() method removes any white spaces before and after the string.
#The rstrip() removes any trailing characters.
#The replace() method replaces all occurences of a string with another string.
#The split() method splits the given string at the specified instance and returns the separated strings as list items.
#The capitalize() method turns only the first character of the string to uppercase and the rest other characters of the string are turned to lowercase.
#The center() method aligns the string to the center as per the parameters given by the user.
#The count() method returns the number of times the given value has occurred within the given string.
#The count() method returns the number of times the given value has occurred within the given string.
#The find() method searches for the first occurrence of the given value and returns the index where it is present
#The index() method searches for the first occurrence of the given value and returns the index where it is present. 
#The isalnum() method returns True only if the entire string only consists of A-Z, a-z, 0-9.
#The isalpha() method returns True only if the entire string only consists of A-Z, a-z.
#The islower() method returns True if all the characters in the string are lower case, else it returns False.
#The isprintable() method returns True if all the values within the given string are printable, if not, then return False.
#The isspace() method returns True only and only if the string contains white spaces, else returns False.
#The istitile() returns True only if the first letter of each word of the string is capitalized, else it returns False.
#The isupper() method returns True if all the characters in the string are upper case, else it returns False.
#The startswith() method checks if the string starts with a given value. 
#The swapcase() method changes the character casing of the string.
#The title() method capitalizes each letter of the word within the string.
a = "Suyash Kumar Singh"
print(len(a))
print("This is the length of Suyash.")
print(a.upper())
print("This is Suyash in uppercase.")
print(a.lower())
print("This is Suyash in lowercase.")
spaceword = "  I am a nice boy.  "
print(spaceword.strip())
print("This removes all the spaces before and after the string, not in between of the string.")
b =")j)))))))))))))))))))))))"
print(b.upper())
print(b.rstrip(")"))
print("It strips the given thing.(Note: The given thing should be trailing)")
print(a.replace("Kumar Singh", "The Great"))
print("It replaces the given thing with another.")
print(a.split(" "))
print("It splits the string into things of a list using the given thing.")
c = "suyAsh"
print(c.capitalize())
print("It capitalizes the first letter, and corrects some errors like turning \"hEllo\" \nto \"Hello\"")
d = "Welcome to My Blog!"
print(d.center(50))
print("It aligns the string to center.")
print(d.count("o"))
print("It counts a specific thing in a string.")
print(d.endswith("g!"))
print("It tells whether a string ends with a specific character or not.")
print(d.endswith("e",4,6))
print("This even tells us whether it ends with a specific character in between, i.e., after slicing.")
hellodel = "I am an honest man. I am also a good person."
print(hellodel.find("I"))
print("This represents the index of the first occurence of the given thing in a string.")
print(hellodel.index("also"))
print("It is similar to Find, but if something is not found in a string, it shows -1. But if we use index, it throws an error.")
print(hellodel.isalnum())
print("It helps us find whether a string is alphanumeric or not.")
hen = "Men"
print(hen.isalpha())
print("It helps us find whether contains only alphabets or other punctuations and numbers as well.")
print(hen.islower())
print("It helps us find whether all the letters of a string is in lowercase or not.")
print(hen.isprintable())
print("It states whether all the characters of a string are printable or not.")
print(hen.isspace())
print("It tells us whether a string contains spaces or not.")
str1 = "World Earth Day"
print(str1.istitle())
print("It tells us whether a string contains words in which all the first letters are capital or not.")
print(str1.isupper())
print("It tells us whether all letters of a string are capital or not.")
print(str1.startswith("W"))
print("It tells us whether a string starts with a specific thing or not.")
print(str1.swapcase())
print("It turns all the letters in uppercase to lowercase and those in lowercase into uppercase.")
print(str1.title())
print("It converts all the first letters of the words of a string into uppercase.")
