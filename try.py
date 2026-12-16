import csv
with open("test.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([140, "Food", "2026-12-08", "lunch"])
    writer.writerow([200, "Food","2026-12-08", "lunch"])
    writer.writerow([150, "Food","2026-12-08", "lunch"])

try:
    print(10 / 0)
except ZeroDivisionError:
    print("can't divide by zero")