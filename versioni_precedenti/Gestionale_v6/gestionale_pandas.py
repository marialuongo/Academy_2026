import psycopg2
from funzioni_pandas import (carica_dati, distribuzione_stipendi, conteggi_per_reparto,
    stipendio_medio_per_reparto, stipendio_massimo, stipendio_minimo,
    statistiche_numpy, filtra_reparto, scegli_reparto)


def menu_pandas():
    try:
        df = carica_dati()
    except (psycopg2.Error, ValueError) as errore:
        print("Errore nel caricamento:", errore)
        return
    if df.empty:
        print("Nessun dipendente presente nel database.")
    while True:
        print("\n======= GESTIONE DIPENDENTI (PANDAS) =======")
        print("1. Visualizza DataFrame dipendenti")
        print("2. Distribuzione degli stipendi")
        print("3. Conteggio dipendenti per reparto")
        print("4. Stipendio medio per reparto")
        print("5. Dipendente con stipendio più alto")
        print("6. Dipendente con stipendio più basso")
        print("7. Statistiche con NumPy")
        print("8. Analisi di un reparto specifico")
        print("0. Torna al menu principale")
        scelta = input("Scelta: ").strip()
        if scelta == "1":
            print(df.to_string(index=False))
        elif scelta == "2":
            print(distribuzione_stipendi(df))
        elif scelta == "3":
            print(conteggi_per_reparto(df))
        elif scelta == "4":
            print(stipendio_medio_per_reparto(df))
        elif scelta == "5":
            print(stipendio_massimo(df).to_string(index=False))
        elif scelta == "6":
            print(stipendio_minimo(df).to_string(index=False))
        elif scelta == "7":
            print(statistiche_numpy(df))
        elif scelta == "8":
            reparto = scegli_reparto(df)
            if reparto is not None:
                dati = filtra_reparto(df, reparto)
                print(dati.to_string(index=False))
                print(distribuzione_stipendi(dati))
        elif scelta == "0":
            break
        else:
            print("Scelta non valida.")
