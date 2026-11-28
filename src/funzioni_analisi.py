import pandas as pd
import numpy as np
from sqlalchemy import text


def carica_dati_analisi(engine):

    query = '''
        SELECT d.id, d.nome, d.cognome, p.reparto,
               d.stipendio, d.data_di_assunzione
        FROM dipendente d
        LEFT JOIN dipartimento p
        ON d.id_dipartimento = p.id_dipartimento
        ORDER BY d.id
    '''

    with engine.connect() as connessione:
        df = pd.read_sql(text(query), connessione)

    df['stipendio'] = pd.to_numeric(
        df['stipendio'], errors='coerce'
    )

    df['data_di_assunzione'] = pd.to_datetime(
        df['data_di_assunzione'], errors='coerce'
    )

    df['reparto'] = df['reparto'].fillna('Non assegnato')

    return df


# Statistiche degli stipendi con NumPy
def statistiche_stipendi(df):

    stipendi = df['stipendio'].dropna().to_numpy()

    if len(stipendi) == 0:
        print('Nessuno stipendio disponibile.')
        return

    print('\n----- STATISTICHE STIPENDI -----')
    print('Numero dipendenti:', len(df))
    print('Stipendi disponibili:', len(stipendi))
    print('Stipendio medio:', round(np.mean(stipendi), 2))
    print('Stipendio mediano:', round(np.median(stipendi), 2))
    print('Stipendio minimo:', round(np.min(stipendi), 2))
    print('Stipendio massimo:', round(np.max(stipendi), 2))
    print('Deviazione standard:', round(np.std(stipendi), 2))
    print('Varianza:', round(np.var(stipendi), 2))
    print('Spesa salariale totale:', round(np.sum(stipendi), 2))


# Dipendenti con stipendio massimo
def stipendio_massimo(df):

    return df[df['stipendio'] == df['stipendio'].max()]


# Dipendenti con stipendio minimo
def stipendio_minimo(df):

    return df[df['stipendio'] == df['stipendio'].min()]


# Calcolo anzianità media in anni
def anzianita_media(df):

    date = df['data_di_assunzione'].dropna()

    if date.empty:
        print('Nessuna data di assunzione disponibile.')
        return

    oggi = pd.Timestamp.today().normalize()

    anzianita = (oggi - date).dt.days / 365.25

    media = np.mean(anzianita.to_numpy())

    print('Anzianità media:', round(media, 2), 'anni')


# Selezione del reparto
def seleziona_reparto(df):

    reparti = sorted(df['reparto'].unique())

    print('\n----- SELEZIONA REPARTO -----')

    for i, reparto in enumerate(reparti, start=1):
        print(f'{i}. {reparto}')

    while True:

        scelta = input('Scegli reparto (0 per annullare): ').strip()

        if scelta == '0':
            return None

        try:
            indice = int(scelta)

            if 1 <= indice <= len(reparti):
                return reparti[indice - 1]

        except ValueError:
            pass

        print('Scelta non valida.')


# Menu statistico condiviso
def menu_statistiche(df, titolo):

    while True:

        print(f'\n===== {titolo.upper()} =====')
        print('1. Statistiche stipendi')
        print('2. Dipendente con stipendio più alto')
        print('3. Dipendente con stipendio più basso')
        print('4. Anzianità media dei dipendenti')
        print('0. Indietro')

        scelta = input('Scelta: ').strip()

        if scelta == '0':
            return

        elif scelta == '1':
            statistiche_stipendi(df)

        elif scelta == '2':
            dati = stipendio_massimo(df)

            if dati.empty:
                print('Nessuno stipendio disponibile.')
            else:
                print(dati.to_string(index=False))

        elif scelta == '3':
            dati = stipendio_minimo(df)

            if dati.empty:
                print('Nessuno stipendio disponibile.')
            else:
                print(dati.to_string(index=False))

        elif scelta == '4':
            anzianita_media(df)

        else:
            print('Scelta non valida.')


# Menu principale delle analisi
def menu_analisi(engine):

    df = carica_dati_analisi(engine)

    if df.empty:
        print('Nessun dipendente presente nel database.')
        return

    while True:

        print('\n===== STATISTICHE =====')
        print('1. Analisi generali')
        print('2. Analisi per reparto')
        print('0. Indietro')

        scelta = input('Scelta: ').strip()

        if scelta == '0':
            return

        elif scelta == '1':
            menu_statistiche(df, 'Analisi generali')

        elif scelta == '2':

            reparto = seleziona_reparto(df)

            if reparto is not None:

                dati_reparto = df[df['reparto'] == reparto]

                menu_statistiche(
                    dati_reparto, f'Analisi {reparto}'
                )

        else:
            print('Scelta non valida.')
