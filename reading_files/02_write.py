
file_to_write = "py_file.txt"
text_to_write = "qweqweqwe 123"
text_to_add = " content add"

# overwrite no text
with open(file_to_write, mode="w") as to_write:
    to_write.write(text_to_write)
print(to_write)

with open(file_to_write) as read_file:
    content = read_file.read()
print(content)

# da append
with open(file_to_write, mode="a") as to_add:
    to_add.write(text_to_add)
print(to_add)

with open(file_to_write) as read_file:
    content = read_file.read()
print(content)
