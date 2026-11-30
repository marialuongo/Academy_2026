from sqlalchemy import text
import pandas as pd
from .funzioni_validazione import (
    pulisci_testo,
    valida_nome,
    valida_email,
    valida_data,
    valida_stipendio
)


def scegli_reparto(engine):
    with engine.connect() as connessione:
        reparti = connessione.execute(text('SELECT id_dipartimento, reparto FROM dipartimento ORDER BY id_dipartimento')).all()
    if not reparti:
        print('Nessun reparto disponibile.')
        return None
    for id_reparto, reparto in reparti:
        print(f'{id_reparto}. {reparto}')
    while True:
        scelta = input('ID reparto (0 per annullare): ').strip()
        if scelta == '0':
            return None
        for id_reparto, reparto in reparti:
            if scelta == str(id_reparto):
                return id_reparto, reparto
        print('Reparto non valido.')


def aggiungi_dipendente(engine):

    while True:
        try:
            numero = int(input('Quanti dipendenti vuoi inserire? '))

            if numero > 0:
                break

        except ValueError:
            pass

        print('Inserisci un numero intero positivo.')

    for i in range(numero):

        print(f'\nDipendente {i+1} di {numero}')

        dati = {}

        # Validazione nome e cognome
        for campo in ['nome', 'cognome']:

            while True:
                valore = pulisci_testo(input(f'{campo.capitalize()}: '))

                if valida_nome(valore):
                    dati[campo] = valore
                    break

                print(f'{campo.capitalize()} non valido.')

        # Validazione email
        while True:

            email = input('Email: ').strip().lower()

            if not valida_email(email):
                print('Email non valida.')
                continue

            with engine.connect() as connessione:

                esiste = connessione.execute(
                    text('''
                        SELECT 1 FROM dipendente
                        WHERE lower(trim(email)) = :email
                    '''),
                    {'email': email}
                ).first()

            if esiste:
                print('Email già presente nel database.')
                continue

            dati['email'] = email
            break

        # Validazione data di assunzione
        while True:

            try:
                dati['data_di_assunzione'] = valida_data(
                    input('Data di assunzione: ').strip()
                )
                break

            except ValueError as errore:
                print(errore)

        # Validazione stipendio
        while True:

            try:
                dati['stipendio'] = valida_stipendio(
                    input('Stipendio: ').strip()
                )
                break

            except ValueError as errore:
                print(errore)

        # Selezione reparto
        reparto = scegli_reparto(engine)

        if reparto is None:
            return

        dati['id_dipartimento'] = reparto[0]

        # Riepilogo dei dati inseriti
        print('\n----- RIEPILOGO DIPENDENTE -----')
        print('Nome:', dati['nome'])
        print('Cognome:', dati['cognome'])
        print('Email:', dati['email'])
        print('Data di assunzione:', dati['data_di_assunzione'])
        print('Stipendio:', dati['stipendio'])
        print('Reparto:', reparto[1])

        # Conferma caricamento
        while True:

            conferma = input(
                '\nConfermi il caricamento nel database? (s/n): '
            ).strip().lower()

            if conferma in ['s', 'n']:
                break

            print('Inserisci s oppure n.')

        if conferma == 'n':
            print('Inserimento annullato.')
            continue

        # Inserimento nel database
        with engine.begin() as connessione:

            connessione.execute(text('''
                INSERT INTO dipendente
                (nome, cognome, email, data_di_assunzione,
                 stipendio, id_dipartimento)
                VALUES
                (:nome, :cognome, :email, :data_di_assunzione,
                 :stipendio, :id_dipartimento)
            '''), dati)

        print('Dipendente inserito nel database.')

def cerca_dipendente(engine):
    cognome = pulisci_testo(input('Cognome: '))
    if not valida_nome(cognome):
        print('Cognome non valido.')
        return
    with engine.connect() as connessione:
        righe = connessione.execute(text('''SELECT d.id,d.nome,d.cognome,d.email,p.reparto,d.stipendio
            FROM dipendente d LEFT JOIN dipartimento p ON d.id_dipartimento=p.id_dipartimento
            WHERE lower(d.cognome)=lower(:cognome) ORDER BY d.nome'''), {'cognome': cognome}).all()
    if not righe:
        print('Nessun dipendente trovato.')
    for riga in righe:
        print(' | '.join(str(v) if v is not None else 'Non indicato' for v in riga))

def esporta_dipendenti(engine, config):

    # Estrazione dei dipendenti dal database
    query = """
        SELECT d.id, d.nome, d.cognome, d.email,
               d.data_di_assunzione, d.stipendio, p.reparto
        FROM dipendente d
        LEFT JOIN dipartimento p
            ON d.id_dipartimento = p.id_dipartimento
        ORDER BY d.id
    """

    with engine.connect() as connessione:
        df = pd.read_sql(text(query), connessione)

    if df.empty:
        print('Nessun dipendente da esportare.')
        return

    # Creazione della cartella di destinazione
    cartella = config['path_export']
    cartella.mkdir(parents=True, exist_ok=True)

    percorso = cartella / 'dipendenti.csv'

    # Esportazione dei dati in formato CSV
    df.to_csv(
        percorso,
        sep=';',
        index=False,
        encoding='utf-8-sig'
    )

    print('Dipendenti esportati:', len(df))
    print('File salvato:', percorso)
