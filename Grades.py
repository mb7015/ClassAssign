Marks_Sheet = [45, 89, 72, 90, 56, 32, 77, 95, 60]

def grade_marks(marks):
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)
    return average, highest, lowest

avg, high, low = grade_marks(Marks_Sheet)
print(f"Average Mark: {avg}")
print(f"Highest Mark: {high}")
print(f"Lowest Mark: {low}")

print("." * 50)

Marks_Sheet = [45, 89, 72, 90, 56, 32, 77, 95, 60]

def Average_marks(marks):
    average = sum(marks) / len(marks)
    return average

# ---- Main Logic ----
average = Average_marks(Marks_Sheet)

# Analyse based on average marks
def grade_analysis(average):
    if average >= 80:
        print("Performance: Excellent 🌟")
    elif average >= 70:
        print("Performance: Good 👍")
    elif average >= 60:
        print("Performance: Fair 🙂")
    else:
        print("Performance: Needs Improvement ❗")

# Call the function
grade_analysis(average)
