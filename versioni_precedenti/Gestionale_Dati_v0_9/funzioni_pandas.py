import pandas as pd
import numpy as np
from connessione import connetti_database


def carica_dati():
    connessione = connetti_database()
    try:
        with connessione.cursor() as cursore:
            cursore.execute("""
                SELECT d.id, d.nome, d.cognome, p.reparto,
                       d.stipendio, d.data_di_assunzione
                FROM dipendente d
                LEFT JOIN dipartimento p
                    ON d.id_dipartimento = p.id_dipartimento
            """)
            df = pd.DataFrame(cursore.fetchall(), columns=[
                "id", "nome", "cognome", "reparto", "stipendio", "data_di_assunzione"
            ])
    finally:
        connessione.close()
    df["stipendio"] = df["stipendio"].astype(float)
    df["reparto"] = df["reparto"].fillna("Non assegnato")
    return df


def distribuzione_stipendi(df):
    return df["stipendio"].describe().round(2)


def conteggi_per_reparto(df):
    return df.groupby("reparto")["id"].count()


def stipendio_medio_per_reparto(df):
    return df.groupby("reparto")["stipendio"].mean().round(2)


def stipendio_massimo(df):
    return df[df["stipendio"] == df["stipendio"].max()]


def stipendio_minimo(df):
    return df[df["stipendio"] == df["stipendio"].min()]


def statistiche_numpy(df):
    stipendi = df["stipendio"].dropna().to_numpy()
    if len(stipendi) == 0:
        return "Nessuno stipendio disponibile."
    return pd.Series({"Media": np.mean(stipendi), "Mediana": np.median(stipendi),
                      "Deviazione standard (popolazione)": np.std(stipendi),
                      "Minimo": np.min(stipendi), "Massimo": np.max(stipendi)}).round(2)


def filtra_reparto(df, reparto):
    return df[df["reparto"] == reparto]


def scegli_reparto(df):
    reparti = sorted(df["reparto"].unique())
    if not reparti:
        print("Nessun reparto con dipendenti disponibile.")
        return None
    for i, reparto in enumerate(reparti, start=1):
        print(f"{i}. {reparto}")
    try:
        scelta = int(input("Scegli reparto: "))
        if 1 <= scelta <= len(reparti):
            return reparti[scelta - 1]
    except ValueError:
        pass
    print("Scelta non valida.")
    return None
