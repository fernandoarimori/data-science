total = float(0.)
user_input = float(0.)
while True:
    new_input = input("Digite um valor: ")
    if new_input == "":
        break
    user_input = float(new_input)
    total+=user_input
print("O vlaor total é de: ", total)