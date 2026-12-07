import csv
data = {
    'Name':['Anu', 'Binu', 'Cinu'],
    'Age':[20, 21, 19],
    'Mark':[90, 85, 95]
}
with open("student.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(data.keys())
    for row in zip(*data.values()):
        writer.writerow(row)
print("CSV file created successfully.")
with open("student.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)