#esercizio 1 

età = int(input("Inserisci la tua età"))

patenti = input("Possiedi la patente di guida? (si/no)")

utenti  = età >= 18 and patenti == "si"


#esercizio2

prestito1 = int(input("Giorni di possesso da parte del cliente"))

prestito2 = int(input("Giorni di prestito prestabilito"))

abbonamento = input("Possiedi abbonamento premium? (si/no)")

ingresso = prestito1 <= prestito2 and abbonamento == "si"


