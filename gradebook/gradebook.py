#Import the modules to be used for the gradebook program
import csv         
import statistics   
import sys          

#Assign a grade based on the score
def letter(score):
    if score >=90:
        return"A"
    elif score >=80:
        return "B"
    elif score >=70:
        return"C"
    elif score >=60:
        return "D"
    else:
        return "F"
    
#Read student details from the CSV file
def load_students(filename):
    students = []

    with open(filename,"r") as file:
        reader = csv.DictReader(file)

        for row in reader:

           # Convert score into integer
            try:
                score = int(row["score"])
            except ValueError:
                print(f"Warning: Invalid score for {row['name']}. Skipping student.")
                continue

            # Add the student details to the list
            students.append({
                "name": row["name"],
                "course": row["course"],
                "score": score,
                "grade": letter(score)
            })
        return students

# Calculate class statistics    
def calculate_stats(students):
    scores = [student["score"]for student in students]

    return{
        "count": len(scores),
        "mean": statistics.mean(scores),
        "median": statistics.median(scores),
        "highest": max(scores),
        "lowest": min(scores)   
    }

# Generate a report of student scores and class statistics
def generate_report(students, stats, filename):
    students = sorted(students, key=lambda student: student["score"], reverse=True)  

    with open(filename,"w") as file:
        file.write("GRADEBOOK REPORT\n")
        file.write("================\n\n")

        for student in students:
            file.write(
                f"{student['name']} | {student['course']} | "
                f"{student['score']} | {student['grade']}\n"
            )

        file.write("\nCLASS STATISTICS\n")
        file.write("================\n")
        file.write(f"Number of students: {stats['count']}\n")
        file.write(f"Mean score: {stats['mean']: .2f}\n")
        file.write(f"Median score: {stats['median']: .2f}\n")
        file.write(f"Highest score: {stats['highest']}\n")
        file.write(f"Lowest score: {stats['lowest']}\n")

# Run the gradebook program
def main():

    if len(sys.argv) != 2:
        print("Usage: python gradebook.py students.csv")
        return
    
    filename = sys.argv[1]

    try:
        students = load_students(filename)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found. ")
        return
    
    stats = calculate_stats(students)
    generate_report(students, stats, "report.txt")

# Start program
if __name__ == "__main__":
    main()