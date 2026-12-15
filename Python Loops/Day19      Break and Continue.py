for i in range(12):
    if i == 10:
        break
    print((i+1), "x 5")
    print(5*(i+1), "This is the product of the above sum")

    
print("I have left the loop.")
print("""


""")
for u in range(11):
    if u == 10:
        print("I have left the iteration.")
        continue
    print(u+1, "x 6" )
    print(6*(u+1), "This is the product of the above sum")
