import pandas as pd
from sqlalchemy import text, inspect
from .funzioni_validazione import CAMPI, CAMPI_SQL, valida_dipendente

def seleziona_fonti(config):
    fonti = [(tipo, config['path_'+tipo]) for tipo in ['csv','excel','json']]
    disponibili = []
    for tipo, percorso in fonti:
        if percorso.is_file():
            disponibili.append((tipo, percorso))
            print(f'{len(disponibili)}. {tipo} - {percorso.name}')
        else:
            print(f'Non disponibile: {tipo} - {percorso.name}')
    if not disponibili: return []
    while True:
        scelta = input('Seleziona numeri separati da virgola, T = tutte, 0 = annulla: ').strip().lower()
        if scelta == '0': return []
        if scelta == 't': return disponibili
        try:
            indici = list(dict.fromkeys(int(x.strip()) for x in scelta.split(',')))
            if all(1 <= i <= len(disponibili) for i in indici):
                return [disponibili[i-1] for i in indici]
        except ValueError: pass
        print('Scelta non valida.')

def estrai_dati(fonti):
    raccolta = []
    for tipo, percorso in fonti:
        if tipo == 'csv':
            df = pd.read_csv(percorso, sep=None, engine='python', encoding='utf-8-sig', dtype='string')
        elif tipo == 'excel': df = pd.read_excel(percorso, dtype='string')
        elif tipo == 'json': df = pd.read_json(percorso, dtype=False, convert_dates=False)
        else: raise ValueError('Fonte non supportata')
        df.columns = df.columns.str.strip().str.lower()
        mancanti = set(CAMPI) - set(df.columns)
        if mancanti: raise ValueError(f'{percorso.name}: colonne mancanti {sorted(mancanti)}')
        df['fonte'] = tipo
        df['file_origine'] = str(percorso)
        df['riga_origine'] = range(1,len(df)+1)
        raccolta.append(df)
        print(f'[EXTRACT] {percorso.name}: {len(df)} righe')
    return pd.concat(raccolta, ignore_index=True)

'''
SE VOGLIO SOSTITUIRE CON LA MEDIA DEL REPARTO LO STIPENDIO NULL
def completa_stipendi_null_media(df, engine):

    df = df.copy()

    # Calcolo dello stipendio medio per reparto dal database
    query = """
        SELECT id_dipartimento,
               ROUND(AVG(stipendio), 2) AS stipendio_medio
        FROM dipendente
        WHERE stipendio IS NOT NULL
        GROUP BY id_dipartimento
    """

    with engine.connect() as connessione:
        medie = pd.read_sql(text(query), connessione)

    # Associazione della media al rispettivo dipartimento
    medie_reparti = medie.set_index(
        'id_dipartimento'
    )['stipendio_medio']

    prima = df['stipendio'].isna().sum()

    # Sostituzione degli stipendi mancanti
    df['stipendio'] = df['stipendio'].fillna(
        df['id_dipartimento'].map(medie_reparti)
    )

    dopo = df['stipendio'].isna().sum()

    print('Stipendi mancanti iniziali:', prima)
    print('Stipendi completati:', prima - dopo)
    print('Stipendi ancora mancanti:', dopo)

    return df
'''
def trasforma_dati(df):
    validi, scarti = [], {}
    for indice, riga in df.iterrows():
        dati, motivi = valida_dipendente(riga)
        if motivi: scarti[indice] = '; '.join(motivi)
        else: validi.append(dict(dati, indice=indice))
    puliti = pd.DataFrame(validi, columns=CAMPI+['indice']).set_index('indice')
    # Conflitti: nessuna precedenza arbitraria tra fonti.
    for email, gruppo in puliti.groupby('email'):
        if len(gruppo[CAMPI].drop_duplicates()) > 1:
            for i in gruppo.index: scarti[i] = 'Conflitto: stessa email con dati differenti'
        else:
            for i in gruppo.index[1:]: scarti[i] = 'Duplicato tra record validi (email)'
    return puliti.drop(index=list(set(scarti).intersection(puliti.index))), scarti

def associa_dipartimenti(df, connessione, scarti):
    reparti = pd.read_sql(text('SELECT id_dipartimento, reparto FROM dipartimento'), connessione)
    reparti['chiave'] = reparti['reparto'].str.strip().str.lower().str.replace(r'\s+', ' ', regex=True)
    if reparti['chiave'].duplicated().any(): raise ValueError('Reparti ambigui nel DB')
    df = df.copy()
    df['id_dipartimento'] = df['reparto'].str.lower().map(reparti.set_index('chiave')['id_dipartimento'])
    for i in df.index[df['id_dipartimento'].isna()]: scarti[i] = 'Reparto inesistente'
    df = df.dropna(subset=['id_dipartimento'])
    df['id_dipartimento'] = df['id_dipartimento'].astype(int)
    return df

def controlla_dati_database(df, scarti, engine):
    with engine.connect() as connessione:
        if not all(inspect(connessione).has_table(t) for t in ['dipendente','dipartimento']):
            raise ValueError('Tabelle dipendente e dipartimento mancanti')
        df = associa_dipartimenti(df, connessione, scarti)
        esistenti = pd.read_sql(text('SELECT email FROM dipendente'), connessione)
    esistenti['email'] = esistenti['email'].astype('string').str.strip().str.lower()
    df['email'] = df['email'].astype('string')
    confronto = df.reset_index().merge(esistenti[['email']].dropna().drop_duplicates(), on='email', how='left', indicator=True).set_index('indice')
    for i in confronto.index[confronto['_merge']=='both']: scarti[i] = 'Email già presente nel database'
    return confronto.loc[confronto['_merge']=='left_only', df.columns].copy(), scarti

def salva_csv(df, cartella, prefisso, sessione):
    cartella.mkdir(parents=True, exist_ok=True)
    percorso = cartella / f'{prefisso}_{sessione}.csv'
    df.to_csv(percorso, sep=';', index=False, encoding='utf-8-sig')
    print('File salvato:', percorso)
    return percorso

def salva_scarti(originali, scarti, config, sessione):
    dataset = originali.loc[list(scarti)].copy()
    dataset['motivo_scarto'] = [scarti[i] for i in dataset.index]
    return salva_csv(dataset, config['path_scarti'], 'dataset_scarto', sessione)

def salva_dati_puliti(df, config, sessione):
    return salva_csv(df, config['path_puliti'], 'dataset_pulito', sessione)

def mostra_report(originali, validi, scarti, config, sessione):
    if len(originali) != len(validi) + len(scarti):
        raise ValueError("Numero di righe non coerente.")

    print("\n----- REPORT ETL -----")
    print("Righe originali:", len(originali))
    print("Righe valide:", len(validi))
    print("Righe scartate:", len(scarti))

    report = pd.DataFrame({
        "indicatore": ["Righe originali", "Righe valide", "Righe scartate"],
        "valore": [len(originali), len(validi), len(scarti)]
    })
    salva_csv(report, config["path_report"], "report_etl", sessione)


def conferma(domanda):
    return input(domanda + ' (s/n): ').strip().lower() == 's'


def verifica_caricamento(prima, dopo, attesi):
    if dopo - prima != attesi:
        raise ValueError("Numero di dipendenti inseriti non coerente.")


def carica_dati(df, engine):
    with engine.begin() as connessione:
        prima = connessione.execute(
            text("SELECT COUNT(*) FROM dipendente")
        ).scalar()

        df[CAMPI_SQL].to_sql(
            "dipendente", con=connessione,
            if_exists="append", index=False
        )

        dopo = connessione.execute(
            text("SELECT COUNT(*) FROM dipendente")
        ).scalar()

        verifica_caricamento(prima, dopo, len(df))

    print("Dipendenti prima:", prima)
    print("Dipendenti inseriti:", dopo - prima)
    print("Dipendenti dopo:", dopo)
    print("Verifica caricamento: OK")
    return dopo - prima
