#%%
file_name = "story.txt"
open_file = open(file_name)

print(open_file)

content = open_file.read()
print(content)


open_file.close()

# MODO COMO É FEITO, ele abre e fecha o file
with open(file_name) as open_file:
    content_com_with = open_file.read()
print(content_com_with)

