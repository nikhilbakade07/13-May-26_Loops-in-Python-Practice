# Task 1: Print numbers from 1 to 10 using a for loop
for i in range(1, 11):
    print(i, end=" ")
print("\n" + "="*40)

# Task 2: Print even numbers from 1 to 20
for i in range(2, 21, 2):
    print(i, end=" ")
print("\n" + "="*40)

# Task 3: Print each character of your name using a loop
name = "Alex"
for char in name:
    print(char)
print("="*40)

# Task 4: Print the multiplication table of 7
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")
print("="*40)

# Task 5: Find the sum of numbers from 1 to 100
total_sum = 0
for i in range(1, 101):
    total_sum += i
print(f"Sum of 1 to 100: {total_sum}")
print("="*40)

# Task 6: Use a while loop to print numbers from 10 to 1
num = 10
while num >= 1:
    print(num, end=" ")
    num -= 1
print("\n" + "="*40)

# Task 7: Print all odd numbers between 1 and 50
for i in range(1, 51, 2):
    print(i, end=" ")
print("\n" + "="*40)

# Task 8: Count how many vowels are in a string
text = "Python Programming"
vowels = "aeiouAEIOU"
vowel_count = 0
for char in text:
    if char in vowels:
        vowel_count += 1
print(f"Vowel count: {vowel_count}")
print("="*40)

# Task 9: Reverse a string using a loop
original_str = "Python"
reversed_str = ""
for char in original_str:
    reversed_str = char + reversed_str
print(f"Reversed: {reversed_str}")
print("="*40)

# Task 10: Find factorial of a number
n = 5
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"Factorial of {n}: {factorial}")
