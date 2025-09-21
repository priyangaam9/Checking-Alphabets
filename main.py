#This program identifies a character 

character = input("Enter one character: ")
if character in "0123456789": 
    print("Your character is a number")
elif character in "abcdefghijklmnopqrstuvwxyz": 
    print("Your character is a letter")
else: 
    print("Your charcter is a special character/symbol")
