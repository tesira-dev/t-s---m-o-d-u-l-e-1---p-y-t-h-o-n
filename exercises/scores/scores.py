import csv
import statistics

scores = []
students= []

with open("scores.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        score = int(row["scores"])
        scores.append(score)
        students.append({
            "name": row["name"],
            "scores": score
        })
    top_student = max(students, key=lambda student: student["scores"])
    bottom_student = min(students, key=lambda student: student["scores"])

    print("Top student:", top_student["name"], "-", top_student["scores"])
    print("Bottom student:", bottom_student["name"], "-", bottom_student["scores"])

print("Mean score:", statistics.mean(scores))
print("Median score:", statistics.median(scores))
print("Highest score:", max(scores))
print("Lowest score:", min(scores))