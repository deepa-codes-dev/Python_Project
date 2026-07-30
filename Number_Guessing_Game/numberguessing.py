import random
b=random.randint(1,100)

while True:
 a=int(input("Guess a number: "))
 if a>=1 and a<=100:
    if a==b:
        print("Congratulations! You guessed the number.")
        break
    elif a<b:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
 else:
    print("Invalid input. Please enter a number between 1 and 100.")        