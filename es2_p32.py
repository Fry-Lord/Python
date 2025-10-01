# username.py: nome dell'utente di un servizio Web
# input dei dati
cognome = input("Cognome: ")
nome = input("Nome: ")
datanascita = input("Data di nascita (gg/mm/aaaa): ")
# costruzione dello username
uname = cognome[:3] + nome[:3] + datanascita[-2:]
uname = uname.lower()
# output del risultato
print("Il tuo username è:", uname)