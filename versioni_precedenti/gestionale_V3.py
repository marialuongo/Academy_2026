
import csv

NOME_FILE = "dipendenti.csv"
CAMPI = ["nome", "cognome", "reparto", "stipendio"]


def chiave_reparto(dipendente):
    return dipendente["reparto"].lower()


def carica_dipendenti():
    dipendenti = []

    try:
        with open(NOME_FILE, "r", newline="", encoding="utf-8-sig") as file:
            lettore = csv.DictReader(file)
            for riga in lettore:
                dipendente = {
                    "nome": riga["nome"],
                    "cognome": riga["cognome"],
                    "reparto": riga["reparto"],
                    "stipendio": float(riga["stipendio"])
                }
                dipendenti.append(dipendente)
        print("Dipendenti caricati dal file CSV.")
    except FileNotFoundError:
        print("File CSV non trovato: archivio inizialmente vuoto.")
    except (ValueError, KeyError, csv.Error) as errore:
        print("Errore nella lettura dei dati:", errore)
        print("Controlla il file CSV prima di aggiungere nuovi dipendenti.")
        return None

    return dipendenti


def salva_dipendenti(dipendenti):
    try:
        with open(NOME_FILE, "w", newline="", encoding="utf-8") as file:
            scrittore = csv.DictWriter(file, fieldnames=CAMPI)
            scrittore.writeheader()
            scrittore.writerows(dipendenti)
        print("Archivio CSV aggiornato.")
        return True
    except (OSError, csv.Error) as errore:
        print("Impossibile salvare il file:", errore)
        return False


def aggiungi_dipendente(dipendenti):
    nome = input("Nome: ").strip()
    cognome = input("Cognome: ").strip()
    reparto = input("Reparto: ").strip()

    if not nome or not cognome or not reparto:
        print("Nome, cognome e reparto sono obbligatori.")
        return

    try:
        stipendio = float(input("Stipendio: "))
        if stipendio < 0:
            print("Lo stipendio non può essere negativo.")
            return
    except ValueError:
        print("Lo stipendio deve essere un numero.")
        return

    dipendente = {
        "nome": nome,
        "cognome": cognome,
        "reparto": reparto,
        "stipendio": stipendio
    }

    dipendenti.append(dipendente)
    if salva_dipendenti(dipendenti):
        print("Dipendente aggiunto e salvato.")
    else:
        print("Dipendente aggiunto in memoria, ma NON salvato su disco.")


def cerca_dipendente(dipendenti):
    cognome = input("Cognome da cercare: ").strip().lower()
    trovato = False

    for dipendente in dipendenti:
        if dipendente["cognome"].lower() == cognome:
            print("Nome:", dipendente["nome"],
                  "| Cognome:", dipendente["cognome"],
                  "| Reparto:", dipendente["reparto"],
                  "| Stipendio:", dipendente["stipendio"], "euro")
            trovato = True

    if not trovato:
        print("Dipendente non trovato.")


def mostra_dipendenti(dipendenti):
    if len(dipendenti) == 0:
        print("Nessun dipendente presente.")
        return

    ordinati = sorted(dipendenti, key=chiave_reparto)
    print("\n--- ELENCO DIPENDENTI PER REPARTO ---")
    for dipendente in ordinati:
        print("Nome:", dipendente["nome"],
              "| Cognome:", dipendente["cognome"],
              "| Reparto:", dipendente["reparto"],
              "| Stipendio:", dipendente["stipendio"], "euro")


def menu():
    dipendenti = carica_dipendenti()
    if dipendenti is None:
        print("Gestionale interrotto per evitare la perdita dei dati.")
        return

    while True:
        print("\n--- GESTIONALE AZIENDALE ---")
        print("1. Aggiungi dipendente")
        print("2. Cerca dipendente per cognome")
        print("3. Visualizza dipendenti ordinati per reparto")
        print("4. Esci")

        scelta = input("Scegli un'opzione: ")

        if scelta == "1":
            aggiungi_dipendente(dipendenti)
        elif scelta == "2":
            cerca_dipendente(dipendenti)
        elif scelta == "3":
            mostra_dipendenti(dipendenti)
        elif scelta == "4":
            print("Arrivederci!")
            break
        else:
            print("Opzione non valida.")



menu()

