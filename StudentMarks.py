Marks_Sheet = [45, 89, 72, 90, 56, 32, 77, 95, 60]

#Print ("Given Marks : ", marks)

Marks_Sheet = [marks for marks in Marks_Sheet if marks >=40]

print ("Given Marks : ", Marks_Sheet)

print("." * 50)

# Print all marks, highlighting those below 40
for mark in Marks_Sheet:
    if mark < 40:
        print(f"Mark: {mark}  <-- Below 40 ❌")
    else:
        print(f"Mark: {mark}")

print("." * 50)

for mark in range(len(Marks_Sheet)):
    for grades in range(len(Marks_Sheet) - mark - 1):
        # Change '>' to '<' for descending order
        if Marks_Sheet[grades] < Marks_Sheet[grades + 1]:
            temp = Marks_Sheet[grades]
            Marks_Sheet[grades] = Marks_Sheet[grades + 1]
            Marks_Sheet[grades + 1] = temp

print("Sorted Marks (Descending) Using Bubble Sort:", Marks_Sheet)


