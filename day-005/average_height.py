student_heights = input("Enter the heights of the students: ").split(", ")
for n in range(0, len(student_heights)):
    student_heights[n] = int(student_heights[n])

total_height = 0
count = 0
average_height = 0
for height in student_heights:
    total_height += height
    count += 1
average_height = round((total_height / count), 2)

print(f"Total height = {total_height}\n"
      f"Number of students = {count}\n"
      f"Average height = {average_height}\n")
