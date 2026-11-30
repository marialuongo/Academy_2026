from datetime import datetime
from src.configurazione import leggi_configurazione
from src.connessione import crea_engine
from src.gestionale import aggiungi_dipendente, cerca_dipendente
from src.funzioni_etl import (seleziona_fonti, estrai_dati, trasforma_dati,
    controlla_dati_database, salva_scarti, salva_dati_puliti, mostra_report,
    carica_dati, conferma)
#from src.funzioni_etl import completa_stipendi_null_media
from src.funzioni_visualizzazione import genera_grafici
from src.funzioni_analisi import menu_analisi
from sqlalchemy.exc import SQLAlchemyError
from src.funzioni_ai import assistente_ai
from src.gestionale import esporta_dipendenti

def esegui_etl(config, engine):

    fonti = seleziona_fonti(config)

    if not fonti:
        return

    sessione = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    dati = estrai_dati(fonti)
    puliti, scarti = trasforma_dati(dati)
    validi, scarti = controlla_dati_database(puliti, scarti, engine)
    #validi = completa_stipendi_null_media(validi, engine) 

    salva_scarti(dati, scarti, config, sessione)
    salva_dati_puliti(validi, config, sessione)
    mostra_report(dati, validi, scarti, config, sessione)

    # Controllo presenza di nuovi dipendenti
    if validi.empty:
        print("Nessun nuovo dipendente da caricare.")
        return

    # Anteprima dei dati puliti
    if conferma("Vuoi visualizzare i dati puliti?"):
        print(validi.to_string(index=False))

    # Conferma caricamento
    if conferma("Confermi il caricamento nel database?"):
        carica_dati(validi, engine)
        print("Pipeline ETL completata!")

        if conferma("Vuoi generare i grafici aggiornati?"):
            genera_grafici(engine, config)

    else:
        print("Caricamento annullato.")


def menu_etl(config, engine):
    while True:
        print('\n===== ETL E DATA VISUALIZATION =====')
        print('1. Avvia ETL\n2. Genera grafici dal database\n0. Indietro')
        scelta = input('Scelta: ').strip()
        if scelta == '0':
            return
        elif scelta == '1':
            esegui_etl(config, engine)
        elif scelta == '2':
            genera_grafici(engine, config)
        else:
            print('Scelta non valida.')


def menu():
    config = leggi_configurazione()
    engine = None
    try:
        while True:
            print('\n===== GESTIONALE DIPENDENTI =====')
            print('1. Inserisci un nuovo dipendente\n2. Cerca un dipendente per cognome\n3. ETL e Data Visualization\n4. EDA\n5. Assistente AI\n6. Esporta dipendenti in CSV\n0. Esci')
            scelta = input('Scelta: ').strip()
            if scelta == '0':
                break
            if scelta not in ('1','2','3','4','5','6'):
                print('Scelta non valida.')
                continue
            try:
                if engine is None:
                    engine = crea_engine()
                if scelta == '1':
                    aggiungi_dipendente(engine)
                elif scelta == '2':
                    cerca_dipendente(engine)
                elif scelta == '3':
                    menu_etl(config, engine)
                elif scelta == '4':
                    menu_analisi(engine)
                elif scelta == '5':
                    assistente_ai()
                elif scelta == '6':
                    esporta_dipendenti(engine, config)
            except (SQLAlchemyError, ValueError, OSError, ImportError) as errore:
                print('Operazione interrotta:', errore)
    finally:
        if engine is not None:
            engine.dispose()


if __name__ == '__main__':
    menu()
