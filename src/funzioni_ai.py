import os
from pathlib import Path

import pandas as pd
import psycopg2
import sqlglot

from sqlglot import exp
from openai import OpenAI, OpenAIError
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]

def crea_client_ai():

    # Caricamento delle variabili d'ambiente
    load_dotenv(ROOT / '.env')

    # Recupero della chiave API
    api_key = os.getenv('OPENAI_API_KEY')

    if not api_key:
        raise ValueError('Chiave API OpenAI mancante.')

    # Creazione del client OpenAI
    return OpenAI(api_key=api_key)

def genera_query(client, domanda):

    istruzioni = """
    Sei un assistente specializzato in PostgreSQL
    per un gestionale aziendale.

    Il database contiene le seguenti tabelle:

    dipendente (
        id,
        nome,
        cognome,
        email,
        data_di_assunzione,
        stipendio,
        id_dipartimento
    )

    dipartimento (
        id_dipartimento,
        reparto,
        sede,
        budget
    )

    La relazione tra le tabelle è:
    dipendente.id_dipartimento =
    dipartimento.id_dipartimento

    Regole:
    - Genera esclusivamente una query SELECT.
    - Utilizza la sintassi PostgreSQL.
    - Utilizza soltanto le tabelle indicate.
    - Non modificare o cancellare dati.
    - Non inventare colonne.
    - Non selezionare indirizzi email.
    - Non utilizzare SELECT *.
    - Restituisci soltanto il codice SQL.
    - Non utilizzare blocchi Markdown.
    - Se la richiesta non è pertinente, restituisci NON_VALIDO.
    """

    # Invio del prompt al modello AI
    risposta = client.responses.create(
        model=os.getenv('OPENAI_MODEL', 'gpt-5'),
        instructions=istruzioni,
        input=domanda,
        store=False
    )

    # Recupero della query generata
    return risposta.output_text.strip()

def controlla_query(query):

    try:
        istruzioni = sqlglot.parse(
            query, read='postgres'
        )

    except sqlglot.errors.ParseError:
        return False

    # Deve essere presente una sola istruzione SQL
    if len(istruzioni) != 1:
        return False

    istruzione = istruzioni[0]

    # Sono consentite soltanto query SELECT
    if not isinstance(istruzione, exp.Select):
        return False

    # Controllo delle operazioni non consentite
    vietate = (
        exp.Insert, exp.Update, exp.Delete,
        exp.Drop, exp.Create, exp.Alter,
        exp.Command, exp.Into, exp.Lock
    )

    if any(isinstance(nodo, vietate)
           for nodo in istruzione.walk()):
        return False

    # Controllo delle tabelle utilizzate
    tabelle_consentite = ['dipendente', 'dipartimento']

    for tabella in istruzione.find_all(exp.Table):

        if tabella.name.lower() not in tabelle_consentite:
            return False

        if tabella.db or tabella.catalog:
            return False

    return True

def esegui_query(query):

    # Connessione tramite utente dedicato alla sola lettura
    connessione = psycopg2.connect(
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT'),
        dbname=os.getenv('DB_NAME'),
        user=os.getenv('DB_AI_USER'),
        password=os.getenv('DB_AI_PASSWORD'),
        connect_timeout=5
    )

    try:
        # Impedisce modifiche ai dati nella transazione
        connessione.set_session(readonly=True)

        with connessione.cursor() as cursore:

            # Limite temporale di esecuzione
            cursore.execute(
                "SET LOCAL statement_timeout = '5s'"
            )

            # Esecuzione della query generata
            cursore.execute(query)

            # Recupero dei nomi delle colonne
            colonne = [
                colonna[0]
                for colonna in cursore.description
            ]

            # Recupero di massimo 100 risultati
            righe = cursore.fetchmany(100)

            # Conversione dei risultati in DataFrame
            return pd.DataFrame(righe, columns=colonne)

    finally:
        connessione.close()

def assistente_ai():

    client = crea_client_ai()

    while True:

        print('\n===== ASSISTENTE AI =====')
        print('Scrivi una domanda sui dati aziendali.')
        print('0. Indietro')

        domanda = input('\nDomanda: ').strip()

        if domanda == '0':
            return

        if not domanda:
            print('Inserisci una domanda.')
            continue

        try:

            # Generazione della query SQL
            query = genera_query(client, domanda)

            # Controllo della query
            if not controlla_query(query):
                print('Query non valida o non consentita.')
                continue

            # Visualizzazione del codice SQL generato
            print('\n----- QUERY GENERATA -----')
            print(query)

            # Conferma prima dell'esecuzione
            conferma = input(
                '\nVuoi eseguire la query? (s/n): '
            ).strip().lower()

            if conferma != 's':
                print('Esecuzione annullata.')
                continue

            # Esecuzione della query
            risultati = esegui_query(query)

            print('\n----- RISULTATI -----')

            if risultati.empty:
                print('Nessun risultato disponibile.')

            else:
                print(risultati.to_string(index=False))

        except (OpenAIError, psycopg2.Error, ValueError) as errore:

            print('Errore:', errore)