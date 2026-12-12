
# WEEK 2 - LOOPS AND LISTS

# Program 1: Multiplication Table

number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# Program 2: Student Names and Marks

names = []
marks = []

for i in range(10):
    name = input(f"Enter name of student {i + 1}: ")
    mark = float(input(f"Enter mark of {name}: "))
    names.append(name)
    marks.append(mark)

highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)

above_average = sum(1 for mark in marks if mark > average)

print("\nHighest scorer:", names[marks.index(highest)], "-", highest)
print("Lowest scorer:", names[marks.index(lowest)], "-", lowest)
print("Class average:", round(average, 2))
print("Students above average:", above_average)


# Program 3: Guess the Number Game

import random

secret_number = random.randint(1, 20)
tries = 0

print("Guess a number between 1 and 20.")

while True:
    guess = int(input("Enter your guess: "))
    tries += 1

    if guess < secret_number:
        print("Too low!")

    elif guess > secret_number:
        print("Too high!")

    else:
        print("Correct! You guessed it in", tries, "tries.")
        break
