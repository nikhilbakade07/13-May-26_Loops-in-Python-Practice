# Task 11: Star pattern
for i in range(1, 6):
    print("*" * i)
print("="*40)

# Task 12: Number pattern
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()
print("="*40)

# Task 13: Check whether a number is prime
number = 29
is_prime = True
if number <= 1:
    is_prime = False
for i in range(2, int(number**0.5) + 1):
    if number % i == 0:
        is_prime = False
        break
print(f"Is {number} prime?: {is_prime}")
print("="*40)

# Task 14: Print Fibonacci series up to 20 terms
n_terms = 20
a, b = 0, 1
print("Fibonacci series:")
for _ in range(n_terms):
    print(a, end=" ")
    a, b = b, a + b
print("\n" + "="*40)

# Task 15: Guessing game using while loop
import random
target = random.randint(1, 10)
print("Guess the number between 1 and 10!")
# Simulating a quick interactive loop
while True:
    guess = int(input("Enter your guess: "))
    if guess == target:
        print("Correct! You win.")
        break
    elif guess < target:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
