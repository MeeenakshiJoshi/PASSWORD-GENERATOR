import random

letter =["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
digit = ["0","1","2","3","4","5","6","7","8","9"]
symbol = ["!","@","#","$","%","&","*"]

print("Welcome to my Password Generator!!")
num_letter = int(input("How many letters do you want in your password?\n"))
num_digit = int(input("How many digits do you want in your password?\n"))
num_symbol = int(input("how many symbols do you want in your password?\n"))

#first make an empty list
password_list = []
for char in range(0,num_letter):
    password_list.append(random.choice(letter)) #instead append() we can use += operator as well

for char in range(0,num_digit):
    password_list.append(random.choice(digit))

for char in range(0,num_symbol):
    password_list.append(random.choice(symbol))

print(password_list)
random.shuffle(password_list)
#using shuffle() so to shuffle the password_list , as to make the characters random at thier position
print(password_list)

password = ""
for char in password_list:
    password += char

print(f"Your password is: {password}")