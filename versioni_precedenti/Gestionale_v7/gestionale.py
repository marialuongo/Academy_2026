import psycopg2
from connessione import connetti_database
from funzioni_sql import (aggiungi_dipendente, cerca_dipendente, mostra_dipendenti,
                         cerca_per_reparto, calcola_stipendio_medio, conta_dipendenti)


def menu():
    connessione = None
    cursore = None
    try:
        connessione = connetti_database()
        cursore = connessione.cursor()
        print('Connessione al database stabilita!')
        while True:
            print('\n======= GESTIONALE DIPENDENTI SQL =======')
            print('1. Aggiungi dipendente')
            print('2. Cerca dipendente per cognome')
            print('3. Visualizza dipendenti ordinati per reparto')
            print('4. Cerca dipendenti per reparto')
            print('5. Calcola stipendio medio per reparto')
            print('6. Conta dipendenti per reparto')
            print('0. Esci')
            scelta = input('Scelta: ').strip()
            try:
                if scelta == '1':
                    aggiungi_dipendente(connessione, cursore)
                elif scelta == '2':
                    cerca_dipendente(cursore)
                elif scelta == '3':
                    mostra_dipendenti(cursore)
                elif scelta == '4':
                    cerca_per_reparto(cursore)
                elif scelta == '5':
                    calcola_stipendio_medio(cursore)
                elif scelta == '6':
                    conta_dipendenti(cursore)
                elif scelta == '0':
                    break
                else:
                    print('Scelta non valida.')
                connessione.commit()
            except (psycopg2.Error, ValueError) as errore:
                connessione.rollback()
                print('Errore:', errore)
    except psycopg2.Error as errore:
        print('Errore di connessione:', errore)
    except (KeyboardInterrupt, EOFError):
        print('\nUscita richiesta.')
    finally:
        if cursore is not None:
            cursore.close()
        if connessione is not None:
            connessione.close()
            print('Connessione chiusa.')


if __name__ == '__main__':
    menu()
