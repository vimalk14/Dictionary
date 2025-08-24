#Task 1
student_marks = {
    "Amit": 85,
    "Priya": 92,
    "Rahul": 78,
    "Sneha": 88,
    "Vikas": 95
}

name = input("Enter the student's name: ")

if name in student_marks:
    print(f"{name}'s marks are: {student_marks[name]}")
else:
    print("Student not found.")

# Task 2
numbers = list(range(1, 11))

first_five = numbers[:5]

reversed_list = first_five[::-1]

print("Original List (1 to 10):", numbers)
print("First five elements:", first_five)
print("Reversed first five elements:", reversed_list)
