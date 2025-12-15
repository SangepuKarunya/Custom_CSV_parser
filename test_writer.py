from custom_csv_writer import CustomCsvWriter

writer = CustomCsvWriter("out.csv")
writer.write_row(["Ram", "20", "Hyderabad"])
writer.write_row(["Sita", "21", "Delhi"])
writer.write_row(["John", "22", "New York"])
writer.close()

print("CSV file written successfully!")
