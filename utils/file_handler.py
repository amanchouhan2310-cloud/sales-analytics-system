def read_sales_data(filename):
    encodings = ['utf-8', 'latin-1', 'cp1252']

    for encoding in encodings:
        try:
            with open(filename, 'r', encoding=encoding) as file:
                lines = file.readlines()

            # Remove header and empty lines
            clean_lines = []
            for line in lines[1:]:
                line = line.strip()
                if line:
                    clean_lines.append(line)

            print(f"File read successfully using {encoding}")
            return clean_lines

        except UnicodeDecodeError:
            continue

        except FileNotFoundError:
            print("Error: File not found.")
            return []

    print("Error: Unable to read file with supported encodings.")
    return []
