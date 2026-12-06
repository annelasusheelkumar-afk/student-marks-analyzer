import csv

def analyze(filename):
    total = 0
    count = 0
    passed = 0
    failed = 0
    highest = 0
    topper = ""
    failed_names = []


    with open(filename, "r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            name = row[0]
            marks = int(row[1])

            total = total + marks
            count = count + 1

            if marks > highest:
                highest = marks
                topper = name

            if marks >= 80:
                grade = "A"
            elif marks >= 60:
                grade = "B"
            elif marks >= 35:
                grade = "C"
            else:
                grade = "Fail"

            if marks >= 35:
                passed = passed + 1
            else:
                failed = failed + 1
                failed_names.append(name)
            print(name, marks, grade)

    average = total / count if count > 0 else 0
    print("Summary (Total, Count, Average, Passed, Failed, Highest, Topper):")
    print(total, count, average, passed, failed, highest, topper)
    print("Failed Names:", failed_names)

analyze("students.csv")
