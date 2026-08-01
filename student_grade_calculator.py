print("===== Student Grade Calculator =====")

# Student Name
name = input("Enter Student Name: ")

# Subject Marks
tamil = int(input("Enter Tamil Marks: "))
english = int(input("Enter English Marks: "))
maths = int(input("Enter Maths Marks: "))
science = int(input("Enter Science Marks: "))
social = int(input("Enter Social Marks: "))

# Calculate Total and Average
total = tamil + english + maths + science + social
average = total / 5

# Find Highest and Lowest Marks
highest = max(tamil, english, maths, science, social)
lowest = min(tamil, english, maths, science, social)

# Check Pass or Fail
if tamil >= 35 and english >= 35 and maths >= 35 and science >= 35 and social >= 35:
    result = "Pass"
else:
    result = "Fail"

# Calculate Grade
if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"

# Display Result
print("\n===== Student Report =====")
print("Student Name :", name)
print("Total Marks  :", total)
print("Average      :", round(average, 2))
print("Highest Mark :", highest)
print("Lowest Mark  :", lowest)
print("Grade        :", grade)
print("Result       :", result)