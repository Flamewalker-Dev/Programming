def get_file_size(path):
    with open(path, 'rb') as file:
        file.seek(0, 2)
        return file.tell()

filename = "sample_text.txt"

with open(filename, "w", encoding="utf-8") as f:
    f.write("1строка\n")
    f.write("67\n")
    f.write("12345")

size = get_file_size(filename)
print(f"Размер файла '{filename}': {size} байт.")
