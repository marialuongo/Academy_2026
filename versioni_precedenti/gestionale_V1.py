#Versione gestionale inziale

print("========================================")
print("       GESTIONALE DIPENDENTI V0.1")
print("========================================")

continua = "s"

while continua == "s":
    # Inserimento dei dati del dipendente
    nome = input("Inserisci il nome: ")
    cognome = input("Inserisci il cognome: ")
    reparto = input("Inserisci il reparto: ")
    stipendio = float(input("Inserisci lo stipendio (usa il punto per i decimali): "))

    # Controllo dello stipendio
    while stipendio < 0:
        print("Lo stipendio non può essere negativo.")
        stipendio = float(input("Inserisci nuovamente lo stipendio: "))

    # Visualizzazione dei dati
    print("\n---------- SCHEDA DIPENDENTE ----------")
    print(f"Nome:       {nome}")
    print(f"Cognome:    {cognome}")
    print(f"Reparto:    {reparto}")
    print(f"Stipendio:  {stipendio:.2f} euro")
    print("---------------------------------------")

    continua = input("\nVuoi inserire un altro dipendente? (s/n): ")
    while continua != "s" and continua != "n":
        continua = input("Scelta non valida. Inserisci s oppure n: ")

print("\nChiusura del gestionale. Arrivederci!")
