import time
import csv
from custom_csv_reader import CustomCsvReader

# Custom Reader
start = time.time()
reader = CustomCsvReader("test.csv")
for row in reader:
    pass
custom_time = time.time() - start

# Python CSV Reader
start = time.time()
with open("test.csv") as f:
    csv_reader = csv.reader(f)
    for row in csv_reader:
        pass
csv_time = time.time() - start

print("Custom CSV Time:", custom_time)
print("Python CSV Time:", csv_time)
