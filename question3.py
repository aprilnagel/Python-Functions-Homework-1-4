print('======= GRADE AVERAGE CALCULATOR =======')


grade = []

while True:
    score = input("Enter a grade (or type 'done' to finish): ")
    if score.lower() == 'done':
        break
    try:
        grade.append(float(score))
    except ValueError:
        print("Invalid input. Please enter a numeric grade or 'done' to finish.")

def calculate_average(grade):
    if len(grade) == 0:
        return 0
    return sum(grade) / len(grade)

average = calculate_average(grade)

def get_letter_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'
letter_grade = get_letter_grade(average)

print("===== GRADE REPORT =====")
print("Test Scores:", grade)
print(f"Average Score : {average:.2f}")
print(f"Letter Grade: {letter_grade}")