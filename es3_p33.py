#formattazione testo con metacaratteri
print("C:\documenti\Python\nesercizio.py")
print("C:\documenti\Python\\nesercizio.py")
print(r"C:\documenti\Python\nesercizio.py")
print("Il titolo del libro è \"Informatica\"")

print()
# triple virgolette
print("""\
Questo programma calcola
l'area di un triangolo
conoscendo le misure
di base e altezza.
La formula è:
b x h / 2
""")

#fomrattazione output mediante funzione format()
p = 1200
print('Il prezzo finale è {:.2f}'.format(p))
print('Il prezzo finale è {:10.2f}'.format(p))

print()
età = 18
print('La persona ha {:0d} anni'.format(età))
print('La persona ha {:3d} anni'.format(età))

print()
cognome = "Rossi"
nome = "Mario"
print('{0:10} {1:45} i'.format(cognome, nome))

print()
a = 10
print('{0:3d} {1:5d} {2:10d}'.format(a, a*2, a*3))

print()
peso = 0.160
prezzo = 6.30
totale = peso * prezzo
print( 'Peso = {0:5.3f} Prezzo = {1:10.2f} Totale = {2:10.2f}'.format(peso, prezzo, totale))
print('Peso = {0:5.3f} kg Prezzo = {1:10.2f} \u20AC/kg Totale = {2:10.2f}\u20AC'.format(peso, prezzo, totale))
print('{0:>20} {1:>45}'.format(cognome, nome))
print('{0:^20} {1:^45}'.format(cognome, nome))