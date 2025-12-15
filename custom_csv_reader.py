class CustomCsvReader:
    def __init__(self, file_path):
        self.file = open(file_path, 'r', encoding='utf-8')

    def __iter__(self):
        return self

    def __next__(self):
        row = []
        field = ""
        inside_quotes = False

        while True:
            char = self.file.read(1)

            if not char:
                if field:
                    row.append(field)
                    return row
                self.file.close()
                raise StopIteration

            if char == '"':
                inside_quotes = not inside_quotes

            elif char == ',' and not inside_quotes:
                row.append(field)
                field = ""

            elif char == '\n' and not inside_quotes:
                row.append(field)
                return row

            else:
                field += char
