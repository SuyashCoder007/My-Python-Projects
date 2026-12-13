import time
timestamp = time.strftime('%H%M')
hour = int(time.strftime('%H'))
hour = int(input("Enter hour: "))
#print(hour)

if (hour>=0 and hour<12):
    print("Good morning sir!")
elif(hour>=12 and hour<17):
    print("Good afternoon sir!")
elif(hour>=17 and hour<25):
    print("Good night sir!")
print('You look cool, sir!')
