#coloca-se *args para valores genéricos no parâmetro

def soma (a: float, b: float, *args)->float:
    list_soma = [a,b]+ list(args)
    return sum(list_soma)

def media(a: float, b: float, *args)->float:
    return soma(a, b, *args)/ (len(args)+2)

a = float(input("numero a: "))
b = float(input("numero b: "))
c = float(input("numero c: "))
d = float(input("numero d: "))
e = float(input("numero e: "))

print("A média é: ", media(a, b, c, d, e))