# Custom CSV Parser in Python

## Overview
This project implements a custom CSV reader and writer without using Python's csv module.

## Features
- Handles quoted fields
- Handles commas and newlines inside quotes
- Works line by line (memory efficient)

## Usage

### Reading CSV
```python
from custom_csv_reader import CustomCsvReader

reader = CustomCsvReader("test.csv")
for row in reader:
    print(row)
