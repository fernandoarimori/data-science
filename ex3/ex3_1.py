print("Contagem de 'a' em uma palavra")
word = input("Insira uma palavra: ")
count = 0
n_de_a=0
while count < len(word):
    if word[count]=="a":
        n_de_a+=1
    count+=1
    
print("O número de 'as' em ", word, " é: ", n_de_a)



print("=-=-=-=-=")
word_second = input("Insira uma palavra: ")
for i in word_second:
    if i=="a":
        n_de_a+=1
    count+=1
print("O número de 'as' em ", word_second, " é: ", n_de_a)