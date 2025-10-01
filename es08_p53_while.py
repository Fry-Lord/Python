quoziente = 0
a = int(input("Inserisci il Dividendo: "))
b = int(input("Inserisci il Divisore: "))

while a >= b: 
  a = a - b 
  quoziente = quoziente + 1

print("Quoziente = ", quoziente)
print("Resto = ", a)