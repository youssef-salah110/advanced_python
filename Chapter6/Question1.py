import csv
with open("students.csv", newline='', encoding="utf-8") as file:
    reader = csv.DictReader(file)
    print("Students with score > 80:")
    for row in reader:
        # Convert score from string → int
        score = int(row["Score"])

        if score > 80:
            print(row["Name"])
