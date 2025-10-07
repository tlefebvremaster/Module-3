# ------------------------------ ## MODULE 3
# --------------- ## Exercise 1: String Methods

# TODO: Create a string variable with a sentence
sentence = "Stp t'as pas une cigarette ?"

# TODO: Convert the string to uppercase
print(sentence.upper())

# TODO: Convert the string to lowercase
print(sentence.lower())

# TODO: Capitalize the first letter of each word
print(sentence.title())

# TODO: Replace a word in the string
sentence_replace = sentence.replace("cigarette", "biere")
print(sentence_replace)

# TODO: Split the string into a list of words
mots = sentence.split()
print(mots)

# TODO: Join the list of words back into a string using a different separator
sentence_join = "-".join(mots)
print(sentence_join)

# TODO: Find the position of a specific word in the string
position = sentence.find("cigarette")
position2 = sentence.index("cigarette")
print(position)

# TODO: Check if the string starts with a specific word
commence_par = sentence.startswith("Stp")
print(commence_par)

# TODO: Remove leading and trailing whitespace from a string
sentence_with_space = "   Stp t'as une cigarette ?   "
print(sentence_with_space)
sentence_without_space = sentence_with_space.strip()
print(sentence_without_space)


# --------------- ## Exercise 2: String Formatting

# TODO: Create variables for name, age, and height
name = "jordan"
age = 12
height = 1.50

# TODO: Use the .format() method to create a sentence with these variables
phrase_format = "Je m'appelle {}, j'ai {} ans et je mesure {} m.".format(name, age, height)
print(phrase_format)

# TODO: Use f-strings to create the same sentence
phrase_fstring = f"Je m'appelle {name}, j'ai {age} ans et je mesure {height} m."
print(phrase_fstring)

# TODO: Use the % operator for string formatting
phrase_pourcent = "Je m'appelle %s, j'ai %d ans et je mesure %f m" % (name, age, height)
print(phrase_pourcent)

# TODO: Format a float number to display only two decimal places
phrase_pourcent_2f = "Je m'appelle %s, j'ai %s ans et je mesure %.2f m" % (name, age, height)
print(phrase_pourcent_2f)

# TODO: Create a table-like output using string formatting

# Table header
print("{:<20} {:<10} {:<10}".format("Name", "Age", "Height"))

# Table rows
print("{:<20} {:<10} {:<10}".format("Alice", 25, 1.68))
print("{:<20} {:<10} {:<10}".format("Bob", 30, 1.75))
print("{:<20} {:<10} {:<10}".format("Charlie", 22, 1.80))


# Print all formatted strings


# --------------- ## Exercise 3: For Loops

# TODO: Create a list of numbers
numbers = [1, 12, 16, 13, 28, 32, 54]


# TODO: Use a for loop to print each number in the list
for number in numbers:
    print(number)


# TODO: Use a for loop with enumerate() to print both index and value
for index, value in enumerate(numbers):
    print(f"Index : {index} / Valeur : {value}")


# TODO: Create a dictionary and use a for loop to print all keys and values
person = {
    "prenom": "thomas",
    "age": 19,
    "ville": "paris"
}

for key, value in person.items():
    print(f"Index : {key} / Valeur : {value}")


# TODO: Use a for loop with range() to print numbers from 1 to 10
for i in range(1, 11):
    print(i)


# TODO: Use list comprehension to create a new list of squares of numbers
for number in numbers:
    square_number = number ** 2
    print(square_number)

# Create a list of squares from 1 to 10
# squares = [x**2 for x in range(1, 11)]

# print(squares)


# TODO: Use a nested for loop to create a multiplication table (up to 5x5)
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i*j:3}", end=" ")
    print()


# --------------- ## Exercise 4: While Loops

# TODO: Use a while loop to print numbers from 1 to 10
x = 1
while x <= 10:
    print(x)
    x += 1
    # x = x+1


# TODO: Create a guessing game using a while loop
# (generate a random number and let the user guess until correct)
import random
guess = random.randint(1, 10)
# print(guess)

tentative = 0
while True:
    devine = int(input("Devine le nombre : "))
    tentative += 1

    if devine < guess:
        print("TROP PETIT")
    elif devine > guess:
        print("TROP GRAND")
    else:
        print("BRAVO")
        break

# TODO: Use a while loop to calculate the factorial of a number
n = 5
factoriel = 1
compteur = 1

while compteur <= n:
    factoriel += compteur
    compteur += 1
print(f"factoriel de {n} = {factoriel}")

# TODO: Implement a simple calculator using a while loop
# (continue calculating until the user chooses to exit)
print("CALCULATRICE")

while True:
    print("1. Addition")
    print("2. Soustraction")
    print("3. Division")
    print("4. Multiplication")
    print("5. QUITTER")
    choix = input("Choisir une opération :")
    if choix == 5:
        break
    elif choix in ["1", "2", "3", "4"]:
        a = int(input("Premier nombre :"))
        b = int(input("Deuxieme nombre:"))
        if choix == "1":
            print(f"{a} + {b} = {a + b} ")
        elif choix == "2":
            print(f"{a} - {b} = {a - b} ")
        elif choix == "3":
            print(f"{a} / {b} = {a / b} ")
        elif choix == "4":
            print(f"{a} x {b} = {a * b} ")
    else:
        print("choix invalide")
        break


# --------------- ## Exercise 5: Combining Strings and Loops

# TODO: Create a function that counts the occurrence of each vowel in a string
def compteur_voyelles(texte):
    voyelle = "aeiouyAEIOUY"
    compteur = {}

    for voyelle in "aeiouy":
        compteur[voyelle] = 0


# TODO: Implement a simple Caesar cipher (shift each letter by a fixed amount)
# Simple Caesar Cipher

text = "HELLO WORLD"
shift = 3  # number of letters to shift
result = ""

for char in text:
    if char.isalpha():  # only shift letters
        base = ord('A') if char.isupper() else ord('a')
        # Shift character and wrap around alphabet
        result += chr((ord(char) - base + shift) % 26 + base)
    else:
        result += char  # keep spaces or punctuation unchanged

print("Original:", text)
print("Encrypted:", result)


# TODO: Create a function that generates the NATO phonetic alphabet representation of a word


# NATO Phonetic Alphabet Dictionary
nato_dict = {
    "A": "Alpha", "B": "Bravo", "C": "Charlie", "D": "Delta", "E": "Echo", "F": "Foxtrot",
    "G": "Golf", "H": "Hotel", "I": "India", "J": "Juliett", "K": "Kilo", "L": "Lima",
    "M": "Mike", "N": "November", "O": "Oscar", "P": "Papa", "Q": "Quebec", "R": "Romeo",
    "S": "Sierra", "T": "Tango", "U": "Uniform", "V": "Victor", "W": "Whiskey",
    "X": "X-ray", "Y": "Yankee", "Z": "Zulu"
}


# Function to convert a word to NATO phonetic alphabet
def to_nato(word):
    result = []
    for letter in word.upper():
        if letter in nato_dict:
            result.append(nato_dict[letter])
        else:
            result.append(letter)  # keep non-letters as they are
    return " ".join(result)

# Example usage


print(to_nato("ChatGPT"))


# TODO: Implement a function that checks if a string is a palindrome

def is_palindrome(text):
    # Remove spaces and make lowercase for fair comparison
    cleaned = text.replace(" ", "").lower()
    # Check if the string equals its reverse
    return cleaned == cleaned[::-1]

# Example usage


word = "Racecar"
if is_palindrome(word):
    print(f"'{word}' is a palindrome!")
else:
    print(f"'{word}' is NOT a palindrome.")


# Test each function with sample inputs and print the results

villes = ["paris", "londres", "milan"]
for i in villes:
    print(i)
