class CustomCsvWriter:
    def __init__(self, file_path):
        self.file = open(file_path, 'w', encoding='utf-8')

    def write_row(self, row):
        new_row = []
        for field in row:
            field = str(field)
            if ',' in field or '"' in field or '\n' in field:
                field = field.replace('"', '""')
                field = f'"{field}"'
            new_row.append(field)

        line = ",".join(new_row)
        self.file.write(line + "\n")

    def close(self):
        self.file.close()
