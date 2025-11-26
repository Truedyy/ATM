import random
import math

lower = int(input("Enter lower bound:- "))
upper = int(input("Enter upper bound:- "))

x = random.randint(lower, upper)
chances = int(math.log(upper - lower + 1, 2))

print(f"\n\tYou have only {chances} chances to guess the interger!\n")

count = 0

while count < chances:
    count += 1

    guess = int(input("Guess a number:- "))

    if x == guess:
        print(f"Congradulations you did it in {count} try(s)")
        break
    elif x > guess:
        print("you guessed too small!")
    elif x < guess:
        print("you guessed too high!")

        if count >= chances:
            print(f"\nThe number is {x}\n\tBetter luck next time!")