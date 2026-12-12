print("Welcome to our quiz! Be ready for level 1!")
correct_answer = 0
print("The topic of Level 1 is \"Astronomy\"! There are 3 questions in each level.")
print("So, the first question is as follows:")

ans_2a = input("Which is the only dwarf planet in the inner solar system: ")
if ans_2a == "Ceres":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")
ans_3a = input("What is the name of the spacecraft which carried Neil Armstrong in it: ")
if ans_3a == "Apollo 11":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")
ans_5a = input("In which year was Eris discovered: ")
if ans_5a == "2003":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")
    
print("Now, we are gonna start Level 2: The World.")

ans_1t = input("What is the capital of Bulgaria: ")
if ans_1t == "Sofia":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")
ans_2t = input("What is the currency of Russia called: ")
if ans_2t == "Ruble":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")
ans_3t = input("Which country's flag has a lion in it: ")
if ans_3t == "Sri Lanka":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")

print("Great, now we are proceeding to Round 3: Important Dates.")

ans_1i = input("On which date is World Population Day celebrated: ")
if ans_1i == "11 July":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")
ans_2i = input("On which date is World Literacy Day celebrated: ")
questions =  +1
if ans_2i == "8 September":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")
ans_3i = input("On which date is International Day of Abolition of Slavery celebrated: ")
questions =  +1
if ans_3i == "2 October":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")

print("Now its time for Round 4: Shortcut Keys.")

ans_s1 = input("What is the shortcut key to begin the slideshow in Microsoft Powerpoint: ")
if ans_s1 == "F5":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")
ans_s2 = input("What is the shortcut key to copy the selected text/image, etc.: ")
if ans_s2 == "Ctrl + C":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")
ans_s3 = input("What is the shortcut key to switch between open applications: ")
if ans_s3 == "Alt + Tab":
    print("Correct!")
    correct_answer = +1
else:
    print("Wrong!")

percentage = (correct_answer/12)*100
print("Well done! Here is your marks!")
print(percentage, "%")
if percentage>=80:
    print("Very good!")
    print("You have scored such a good number in about 12 difficult questions!")
else:
    print("Work hard.")
