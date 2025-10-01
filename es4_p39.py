# cambio.py : cambio di denaro da euro a dollari
print("""\
Programma per calcolare
il valore di una somma in dollari
conoscendo il cambio euro/dollaro
""")
# dati di input
euro = float(input("Importo in euro? "))
cambio = float(input("Cambio euro/dollaro? "))
# calcolo
dollari = cambio * euro
# output del risultato
print('{0:^20} {1:^20} {2:^20}'.format("Euro", "Cambio", "Dollari"))
print('{0:^20.2f} {1:^20.2f} {2:^20.2f}'.format(euro, cambio, dollari))