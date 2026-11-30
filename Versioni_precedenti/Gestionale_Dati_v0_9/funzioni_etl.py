import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text, inspect
from sqlalchemy.engine import URL

NOME_FILE = Path(__file__).resolve().parent / "nuovi_dipendenti.csv"
CAMPI = ["nome", "cognome", "email", "reparto", "data_di_assunzione", "stipendio"]
CAMPI_SQL = ["nome", "cognome", "email", "data_di_assunzione", "stipendio", "id_dipartimento"]


def crea_engine():
    
    url = URL.create("postgresql+psycopg2", username="postgres",
                     password='Corso2026',
                     host="localhost", port=5432, database="Dati")
    return create_engine(url)


def estrai_dati(percorso=NOME_FILE):
    percorso = Path(percorso)
    if percorso.suffix.lower() == ".csv":
        df = pd.read_csv(percorso, dtype="string", encoding="utf-8-sig", sep=None, engine="python")
    elif percorso.suffix.lower() in [".xlsx", ".xls"]:
        df = pd.read_excel(percorso, dtype="string")
    else:
        raise ValueError("Formato non supportato: usa CSV, XLSX o XLS.")
    df.columns = df.columns.str.strip().str.lower()
    mancanti = [campo for campo in CAMPI if campo not in df.columns]
    if mancanti:
        raise ValueError("Colonne mancanti: " + ", ".join(mancanti))
    return df[CAMPI].copy()


def visualizza_dati(df):
    print(df.to_string(index=False))


def analizza_qualita(df):
    print("Righe originali:", len(df))
    print("Valori mancanti per colonna:")
    print(df.isna().sum())
    print("Duplicati esatti:", df.duplicated().sum())
    print("Tipi delle colonne:")
    print(df.dtypes)


def filtra_dati(df, validi, scarti, motivo):
    validi = validi.fillna(False)
    if scarti is not None:
        scarti.update({indice: motivo for indice in df.index[~validi]})
    return df.loc[validi].copy()


def salva_scarti(originali, scarti, percorso):
    from datetime import datetime
    cartella = Path(__file__).resolve().parent / "output" / "scarti"
    cartella.mkdir(parents=True, exist_ok=True)
    risultato = originali.loc[list(scarti)].copy()
    risultato["motivo_scarto"] = risultato.index.map(scarti)
    risultato["riga_dati"] = risultato.index + 1
    risultato["file_origine"] = Path(percorso).name
    destinazione = cartella / f"dataset_scarto_{datetime.now():%Y%m%d_%H%M%S_%f}.csv"
    risultato.to_csv(destinazione, index=False, encoding="utf-8-sig")
    print("Dataset scarti:", destinazione)


def trasforma_dati(df, scarti=None):
    df = df.copy()
    # 1. Uniformare tutte le colonne stringa, senza convertire i null in testo.
    for colonna in df.select_dtypes(include=["string", "object"]).columns:
        df[colonna] = df[colonna].astype("string").str.strip().str.capitalize()
    # Le email sono identificativi, non nomi propri.
    df["email"] = df["email"].str.lower()
    df = df.replace(r"^\s*$", pd.NA, regex=True)
    # 2. Eliminare i duplicati esatti dopo la normalizzazione.
    df = filtra_dati(df, ~df.duplicated(), scarti, "Duplicato esatto")
    # 3. Pulire stipendi
    stipendi = df["stipendio"].str.replace("€", "", regex=False).str.replace(" ", "", regex=False)
    italiani = stipendi.str.contains(",", na=False)
    stipendi.loc[italiani] = stipendi.loc[italiani].str.replace(".", "", regex=False).str.replace(",", ".", regex=False)
    df["stipendio"] = pd.to_numeric(stipendi, errors="coerce").astype(float).round(2)
    # 4. Interpretare esplicitamente i formati di data ammessi.
    date_originali = df["data_di_assunzione"].copy()
    date = pd.to_datetime(date_originali, format="%Y-%m-%d", errors="coerce")
    for formato in ["%d/%m/%Y", "%d-%m-%Y", "%Y/%m/%d", "%Y-%m-%d %H:%M:%S"]:
        date = date.fillna(pd.to_datetime(date_originali, format=formato, errors="coerce"))
    # Una data assente è ammessa; una data presente ma non valida no.
    df = filtra_dati(df, date_originali.isna() | date.notna(), scarti, "Data non valida")
    df["data_di_assunzione"] = date.loc[df.index].dt.date
    # 5. Escludere dati obbligatori mancanti o non validi.
    for campo in ["nome", "cognome", "email", "reparto", "stipendio"]:
        df = filtra_dati(df, df[campo].notna(), scarti, f"{campo}: mancante o non valido")
    df = filtra_dati(df, df["stipendio"].between(0, 99999999.99), scarti, "Stipendio fuori intervallo")
    df = filtra_dati(df, df["email"].str.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", na=False), scarti, "Email non valida")
    df = filtra_dati(df, (df["nome"].str.len() <= 100) & (df["cognome"].str.len() <= 100) & (df["email"].str.len() <= 50), scarti, "Campo troppo lungo")
    # 6. Una sola riga valida per email (si conserva la prima).
    df = filtra_dati(df, ~df.duplicated(subset=["email"], keep="first"), scarti, "Email duplicata nel file")
    return df if scarti is not None else df.reset_index(drop=True)


def associa_dipartimenti(df, connessione, scarti=None):
    reparti = pd.read_sql(text("SELECT id_dipartimento, reparto FROM dipartimento"), connessione)
    reparti["chiave"] = reparti["reparto"].str.strip().str.lower()
    if reparti["chiave"].duplicated().any():
        raise ValueError("Reparti ambigui nel database dopo la normalizzazione.")
    mappa = reparti.set_index("chiave")["id_dipartimento"]
    df = df.copy()
    df["id_dipartimento"] = df["reparto"].str.lower().map(mappa)
    print("Righe con reparto sconosciuto:", df["id_dipartimento"].isna().sum())
    df = filtra_dati(df, df["id_dipartimento"].notna(), scarti, "Reparto sconosciuto")
    df["id_dipartimento"] = df["id_dipartimento"].astype(int)
    return df


def prepara_dati(df, connessione, scarti=None):
    # Controlli sul database prima di mostrare il report.
    if not inspect(connessione).has_table("dipendente") or not inspect(connessione).has_table("dipartimento"):
        raise ValueError("Le tabelle dipendente e dipartimento devono già esistere.")
    pronti = associa_dipartimenti(df, connessione, scarti)
    esistenti = pd.read_sql(text("SELECT email FROM dipendente"), connessione)
    email_esistenti = esistenti["email"].astype("string").str.strip().str.lower()
    gia_presenti = pronti["email"].isin(email_esistenti)
    print("Email già presenti nel database:", gia_presenti.sum())
    return filtra_dati(pronti, ~gia_presenti, scarti, "Email gia presente nel database")


def carica_dati(df, engine):
    # Append e transazione: in caso di errore il caricamento viene annullato.
    with engine.begin() as connessione:
        df[CAMPI_SQL].to_sql("dipendente", con=connessione, if_exists="append", index=False)
    return len(df)


def esegui_etl(percorso=NOME_FILE):
    print("\n[EXTRACT]")
    originali = estrai_dati(percorso)
    print("File caricato:", Path(percorso).name)
    print("\n[TRANSFORM]")
    scarti = {}
    puliti = trasforma_dati(originali, scarti)
    print("Pulizia completata. Controllo reparti ed email nel database.")
    engine = crea_engine()
    try:
        with engine.connect() as connessione:
            pronti = prepara_dati(puliti, connessione, scarti)
        salva_scarti(originali, scarti, percorso)
        print("\n----- REPORT ETL -----")
        print("Righe originali:", len(originali))
        print("Righe valide:", len(pronti))
        print("Righe scartate:", len(originali) - len(pronti))
        if input("\nVuoi visualizzare i dati puliti? (s/n): ").strip().lower() == "s":
            visualizza_dati(pronti)
        if pronti.empty:
            print("Nessun nuovo dipendente da caricare.")
            return 0
        if input("\nConfermi il caricamento nel database? (s/n): ").strip().lower() != "s":
            print("Caricamento annullato.")
            return 0
        print("\n[LOAD]")
        numero = carica_dati(pronti, engine)
        print(f"{numero} dipendenti inseriti correttamente.")
        print("\nPipeline ETL completata!")
        return numero
    finally:
        engine.dispose()
