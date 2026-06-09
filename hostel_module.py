import csv

def check_hostel(student_id):

    with open("hostel.csv","r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["id"] == student_id:
                print("Hostel Room:", row["room_no"], "Block:", row["block"])
                return

    print("Not a hostel student")