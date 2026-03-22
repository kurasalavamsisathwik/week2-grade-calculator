# this program is about the calculating the student results and give personalized comments on their result
# my name is vamsi
students = []
all_marks = []

# Input number of students
while True:
    try:
        num_students = int(input("Enter number of students: "))
        if num_students > 0:
            break
        else:
            print("Enter a positive number.")
    except ValueError:
        print("Invalid input! Enter a number.")

# Input data
for i in range(num_students):
    name = input(f"\nEnter name of student {i+1}: ")
    marks = []

    for j in range(3):  # 3 subjects
        while True:
            try:
                mark = float(input(f"Enter marks for subject {j+1}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Invalid input! Enter a number.")

    students.append(name)
    all_marks.append(marks)

# Grade calculation
def get_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

# Comment system
def get_comment(avg):
    if avg >= 90:
        return "Excellent! Keep it up!"
    elif avg >= 75:
        return "Very Good! Well done!"
    elif avg >= 60:
        return "Good performance"
    elif avg >= 50:
        return "Needs improvement"
    else:
        return "Fail - consult teacher"

# Display table
print("\n" + "="*110)
print(f"{'Name':<15}{'Sub1':>8}{'Sub2':>8}{'Sub3':>8}{'Total':>10}{'Average':>12}{'Grade':>8}{'Comment':>25}")
print("="*110)

totals = []

for i in range(num_students):
    marks = all_marks[i]
    total = round(sum(marks), 2)
    avg = round(total / 3, 2)
    grade = get_grade(avg)
    comment = get_comment(avg)

    totals.append(total)

    print(f"{students[i]:<15}{marks[0]:>8.2f}{marks[1]:>8.2f}{marks[2]:>8.2f}"
          f"{total:>10.2f}{avg:>12.2f}{grade:>8}{comment:>25}")

print("="*110)

# Statistics
overall_avg = round(sum(totals) / (num_students * 3), 2)
highest = max(totals)
lowest = min(totals)

print(f"\nOverall Average : {overall_avg:.2f}")
print(f"Highest Total   : {highest:.2f}")
print(f"Lowest Total    : {lowest:.2f}")