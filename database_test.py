import csv

with open("students.csv", mode="r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print("ID:", row["id"])
        print("Name:", row["name"])
        print("Department:", row["department"])
        print("------------------")