# Funzioni del gestionale: tutte le operazioni avvengono in PostgreSQL.
def stampa_dipendenti(righe):
    if not righe:
        print('Nessun dipendente trovato.')
        return
    for nome, cognome, reparto, stipendio in righe:
        importo = f'{stipendio:.2f} euro' if stipendio is not None else 'Non indicato'
        print(f'{nome} {cognome} | Reparto: {reparto} | Stipendio: {importo}')


def scegli_reparto(cursore):
    cursore.execute('''
        SELECT id_dipartimento, reparto
        FROM dipartimento
        ORDER BY id_dipartimento
    ''')
    reparti = cursore.fetchall()
    if not reparti:
        print('Nessun reparto disponibile.')
        return None

    print('\n--- REPARTI DISPONIBILI ---')
    for id_reparto, reparto in reparti:
        print(f'{id_reparto} - {reparto}')

    try:
        id_scelto = int(input('Scegli ID del reparto: '))
    except ValueError:
        print('Inserisci un ID numerico.')
        return None

    for id_reparto, reparto in reparti:
        if id_reparto == id_scelto:
            return id_reparto
    print('Reparto non valido.')
    return None


def aggiungi_dipendente(connessione, cursore):
    nome = input('Nome: ').strip()
    cognome = input('Cognome: ').strip()
    email = input('Email: ').strip()
    data = input('Data assunzione (AAAA-MM-GG, oppure vuoto): ').strip() or None
    try:
        stipendio = float(input('Stipendio: '))
    except ValueError:
        print('Lo stipendio deve essere un numero.')
        return
    if not nome or not cognome or not email or stipendio < 0:
        print('Dati non validi.')
        return

    id_reparto = scegli_reparto(cursore)
    if id_reparto is None:
        return

    cursore.execute('''
        INSERT INTO dipendente
            (nome, cognome, email, data_di_assunzione, stipendio, id_dipartimento)
        VALUES (%s, %s, %s, %s, %s, %s)
    ''', (nome, cognome, email, data, stipendio, id_reparto))
    connessione.commit()
    print('Dipendente aggiunto al database.')


def cerca_dipendente(cursore):
    cognome = input('Cognome: ').strip()
    cursore.execute('''
        SELECT d.nome, d.cognome, p.reparto, d.stipendio
        FROM dipendente d LEFT JOIN dipartimento p
            ON d.id_dipartimento = p.id_dipartimento
        WHERE LOWER(d.cognome) = LOWER(%s)
        ORDER BY d.nome
    ''', (cognome,))
    stampa_dipendenti(cursore.fetchall())


def mostra_dipendenti(cursore):
    id_reparto = scegli_reparto(cursore)
    if id_reparto is None:
        return
    cursore.execute('''
        SELECT d.nome, d.cognome, p.reparto, d.stipendio
        FROM dipendente d LEFT JOIN dipartimento p
            ON d.id_dipartimento = p.id_dipartimento
        WHERE p.id_dipartimento = %s
        ORDER BY p.reparto, d.cognome, d.nome
    ''', (id_reparto,))
    stampa_dipendenti(cursore.fetchall())


def cerca_per_reparto(cursore):
    id_reparto = scegli_reparto(cursore)
    if id_reparto is None:
        return
    cursore.execute('''
        SELECT d.nome, d.cognome, p.reparto, d.stipendio
        FROM dipendente d INNER JOIN dipartimento p
            ON d.id_dipartimento = p.id_dipartimento
        WHERE p.id_dipartimento = %s
        ORDER BY d.cognome, d.nome
    ''', (id_reparto,))
    print('\n--- DIPENDENTI DEL REPARTO SELEZIONATO ---')
    stampa_dipendenti(cursore.fetchall())


def calcola_stipendio_medio(cursore):
    id_reparto = scegli_reparto(cursore)
    if id_reparto is None:
        return
    cursore.execute('''
        SELECT p.reparto, ROUND(AVG(d.stipendio), 2)
        FROM dipartimento p LEFT JOIN dipendente d
            ON d.id_dipartimento = p.id_dipartimento
        WHERE p.id_dipartimento = %s
        GROUP BY p.id_dipartimento, p.reparto
    ''', (id_reparto,))
    risultato = cursore.fetchone()
    if risultato is None:
        print('Reparto non trovato.')
    elif risultato[1] is None:
        print('Stipendio medio non disponibile.')
    else:
        print(f'{risultato[0]}: {risultato[1]:.2f} euro')


def conta_dipendenti(cursore):
    id_reparto = scegli_reparto(cursore)
    if id_reparto is None:
        return
    cursore.execute('''
        SELECT p.reparto, COUNT(d.id)
        FROM dipartimento p LEFT JOIN dipendente d
            ON d.id_dipartimento = p.id_dipartimento
        WHERE p.id_dipartimento = %s
        GROUP BY p.id_dipartimento, p.reparto
        ORDER BY p.reparto
    ''', (id_reparto,))
    for reparto, numero in cursore.fetchall():
        print(f'{reparto}: {numero} dipendenti')
