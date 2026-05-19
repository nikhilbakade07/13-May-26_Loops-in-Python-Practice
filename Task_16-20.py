# Task 16: Find all prime numbers between 1 and 100
print("Primes between 1 and 100:")
for num in range(2, 101):
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            break
    else:
        print(num, end=" ")
print("\n" + "=" * 40)

# Task 17: Pyramid pattern
rows = 5
for i in range(rows):
    print(" " * (rows - i - 1) + "*" * (2 * i + 1))
print("=" * 40)

# Task 18: Remove duplicate characters from a string using loops
dup_str = "programming"
unique_str = ""
for char in dup_str:
    if char not in unique_str:
        unique_str += char
print(f"Without duplicates: {unique_str}")
print("=" * 40)

# Task 19: Count frequency of each character in a string
freq_str = "apple"
freq_dict = {}
for char in freq_str:
    if char in freq_dict:
        freq_dict[char] += 1
    else:
        freq_dict[char] = 1
print(f"Frequencies: {freq_dict}")
print("=" * 40)

# Task 20: Menu-driven calculator
while True:
    print("\n--- Calculator Menu ---")
    print("1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
    choice = input("Select an option (1-5): ")

    if choice == '5':
        print("Exiting calculator.")
        break

    if choice in ['1', '2', '3', '4']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print(f"Result: {num1 + num2}")
        elif choice == '2':
            print(f"Result: {num1 - num2}")
        elif choice == '3':
            print(f"Result: {num1 * num2}")
        elif choice == '4':
            if num2 != 0:
                print(f"Result: {num1 / num2}")
            else:
                print("Error! Division by zero.")
    else:
        print("Invalid choice.")
