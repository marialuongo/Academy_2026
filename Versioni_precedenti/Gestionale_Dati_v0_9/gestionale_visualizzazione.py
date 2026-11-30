from funzioni_etl import crea_engine
from sqlalchemy.exc import SQLAlchemyError


def genera_grafici():
    engine = None
    try:
        from funzioni_visualizzazione import (
            estrai_dati_grafici,
            grafico_distribuzione_reparti, grafico_assunzioni,
            grafico_combinato, grafico_boxplot, grafico_fasce_stipendio)
        engine = crea_engine()
        print('\n[DATA VISUALIZATION]')
        dati = estrai_dati_grafici(engine)
        grafico_distribuzione_reparti(dati['reparti'])
        grafico_assunzioni(dati['assunzioni'])
        grafico_combinato(dati['reparti'])
        grafico_boxplot(dati['dipendenti'])
        grafico_fasce_stipendio(dati['fasce'])
        print('5 grafici salvati nella cartella output/.')
    except (SQLAlchemyError, ImportError, ValueError, KeyError, OSError) as errore:
        print('Errore Data Visualization:', errore)
        print('Verifica librerie, connessione e VIEW del Giorno 8.')
    finally:
        if engine is not None:
            engine.dispose()


if __name__ == '__main__':
    genera_grafici()
