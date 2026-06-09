import csv

def check_bus(student_id):

    with open("bus.csv","r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["id"] == student_id:
                print("Bus No:", row["bus_no"], "Route:", row["route"])
                return

    print("No bus record")