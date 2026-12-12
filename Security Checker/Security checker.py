user_id = 'suyash_krsingh'
password = '********'
entered_id = input("Enter user id: ")
entered_pw = input("Enter password: ")
c_id = entered_id == user_id
c_pw = password == entered_pw
if (user_id == entered_id) and (password == entered_pw):
    print("Login successful.")
else:
    print("Login failed due to incorrect input.")
    if c_id == False:
        print("The ID entered is incorrect.")
    else:
        print("The password entered is incorrect.")
