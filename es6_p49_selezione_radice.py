# radice.py: radice quadrata di un numero
import math

# input del radicando
n = float(input("Numero: "))

# controlla che sia maggiore o uguale a 0
if n >= 0: 
  print('{:10.5f}'.format(math.sqrt(n)))
else:
  print("Il numero inserito è negativo")  