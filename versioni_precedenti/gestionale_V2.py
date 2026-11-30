dipendenti = []


def chiave_reparto(dipendente):
    return dipendente["reparto"].lower()


def aggiungi_dipendente():
    nome = input("Nome: ").strip()
    cognome = input("Cognome: ").strip()
    reparto = input("Reparto: ").strip()

    if not nome or not cognome or not reparto:
        print("Nome, cognome e reparto sono obbligatori.")
        return

    stipendio = float(input("Stipendio: "))
    if stipendio < 0:
        print("Lo stipendio non può essere negativo.")
        return

    dipendente = {
        "nome": nome,
        "cognome": cognome,
        "reparto": reparto,
        "stipendio": stipendio
    }
    dipendenti.append(dipendente)
    print("Dipendente aggiunto.")


def cerca_dipendente():
    cognome = input("Cognome da cercare: ").strip().lower()
    trovati = False

    for dipendente in dipendenti:
        if dipendente["cognome"].lower() == cognome:
            print(dipendente["nome"], dipendente["cognome"],
                  "- Reparto:", dipendente["reparto"],
                  "- Stipendio:", dipendente["stipendio"], "euro")
            trovati = True

    if not trovati:
        print("Nessun dipendente trovato.")


def mostra_dipendenti():
    if len(dipendenti) == 0:
        print("Nessun dipendente inserito.")
        return

    ordinati = sorted(dipendenti, key=chiave_reparto)
    for dipendente in ordinati:
        print("Nome:", dipendente["nome"],
              "| Cognome:", dipendente["cognome"],
              "| Reparto:", dipendente["reparto"],
              "| Stipendio:", dipendente["stipendio"], "euro")


while True:
    print("--- GESTIONALE DIPENDENTI ---")
    print("1. Aggiungi dipendente")
    print("2. Cerca per cognome")
    print("3. Visualizza tutti (ordinati per reparto)")
    print("4. Esci")

    scelta = input("Scelta: ")

    if scelta == "1":
        aggiungi_dipendente()
    elif scelta == "2":
        cerca_dipendente()
    elif scelta == "3":
        mostra_dipendenti()
    elif scelta == "4":
        print("Chiusura gestionale.")
        break
    else:
        print("Scelta non valida.")