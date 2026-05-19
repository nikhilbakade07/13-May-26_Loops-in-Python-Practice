# Initialize empty list
marks_list = []

# 1. Takes marks of 5 students
print("Enter marks for 5 students:")
for i in range(1, 6):
    mark = float(input(f"Student {i} Marks: "))
    marks_list.append(mark)

# 2 & 4. Processing data using loops
total_marks = 0
highest_marks = marks_list[0]
lowest_marks = marks_list[0]

for score in marks_list:
    total_marks += score
    if score > highest_marks:
        highest_marks = score
    if score < lowest_marks:
        lowest_marks = score

average_marks = total_marks / len(marks_list)

# 3. Output calculations
print("\n--- Analysis Performance Results ---")
print(f"Total Marks:   {total_marks}")
print(f"Average Marks: {average_marks:.2f}")
print(f"Highest Marks: {highest_marks}")
print(f"Lowest Marks:  {lowest_marks}")
