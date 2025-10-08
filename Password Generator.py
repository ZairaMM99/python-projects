"""
🔐 Password Generator

A simple Python password generator that creates random and secure passwords based on user preferences.
The user can choose how many letters, numbers, and symbols they want in their password, 
and the program builds a randomized result using the random module.

🧠 Concepts practiced:
- Lists and string manipulation
- Loops (for statements)
- Random selection with random.choice()
- User input and formatted output
"""
import random
letters = [
    # Letras minúsculas
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z',
    # Letras mayúsculas
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
]
numbers = ['0','1','2','3','4','5','6','7','8','9']
symbols = [
    '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
    '-', '_', '=', '+', '[', ']', '{', '}', '|', '\\',
    ':', ';', '"', "'", '<', '>', ',', '.', '?', '/',
    '`', '~'
]
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input("How many symbols would you like?\n"))
nr_numbers = int(input("How many number would you like\n"))

password = ""
for letter in range(nr_letters):
    random_char = random.choice(letters)
    password += random_char

for symbol in range(nr_symbols):
    random_char = random.choice(symbols)
    password += random_char

for number in range(nr_numbers):
    password += random.choice(numbers)

print(f"Your password is: \n {password}")

