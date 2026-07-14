import csv
from pathlib import Path
FILE_PATH = Path(__file__).resolve().parent.parent/"extra_files"/"weather.csv"

with open(FILE_PATH, "r") as f:
    data = list(csv.reader(f))

city = input("City: ")
for row in data[1:]:
    if city == row[0]:
        print(row)

print(data)