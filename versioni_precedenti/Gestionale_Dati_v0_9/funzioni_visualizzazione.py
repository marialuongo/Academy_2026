
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import text

OUTPUT = Path(__file__).resolve().parent / 'output'


def estrai_dati_grafici(engine):
    query = {
        'reparti': 'SELECT * FROM vw_statistiche_reparti ORDER BY reparto',
        'assunzioni': 'SELECT * FROM vw_assunzioni_anno ORDER BY anno',
        'fasce': 'SELECT * FROM vw_fasce_stipendio ORDER BY fascia_stipendio',
        'dipendenti': '''SELECT d.stipendio, p.reparto
            FROM dipendente d JOIN dipartimento p
            ON d.id_dipartimento = p.id_dipartimento'''
    }
    with engine.connect() as connessione:
        return {nome: pd.read_sql(text(sql), connessione) for nome, sql in query.items()}


def salva_grafico(fig, nome_file):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    try:
        fig.tight_layout()
        fig.savefig(OUTPUT / nome_file, dpi=150, bbox_inches='tight')
    finally:
        plt.close(fig)
    print('Salvato:', nome_file)


def nessun_dato(ax):
    ax.text(.5, .5, 'Nessun dato disponibile', ha='center', va='center', transform=ax.transAxes)


def grafico_barre(df, categoria, valore, titolo, unita, nome_file):
    fig, ax = plt.subplots(figsize=(10, 5))
    dati = df.copy()
    dati[valore] = pd.to_numeric(dati[valore], errors='coerce')
    dati = dati.dropna(subset=[categoria, valore])
    if dati.empty:
        nessun_dato(ax)
    else:
        barre = ax.bar(dati[categoria], dati[valore], color='#3975A8')
        ax.bar_label(barre, fmt='%.2f' if unita == 'Euro' else '%.0f', padding=3)
        ax.margins(y=.15)
    ax.set(title=titolo, ylabel=unita)
    ax.tick_params(axis='x', rotation=25)
    ax.grid(axis='y', alpha=.2)
    salva_grafico(fig, nome_file)


def grafico_torta(df, categoria, valore, titolo, nome_file):
    fig, ax = plt.subplots(figsize=(8, 6))
    dati = df.copy()
    dati[valore] = pd.to_numeric(dati[valore], errors='coerce')
    dati = dati[dati[valore] > 0]
    if dati.empty:
        nessun_dato(ax)
    else:
        ax.pie(dati[valore], labels=dati[categoria], autopct='%1.1f%%', startangle=90,
               colors=sns.color_palette('pastel', len(dati)))
    ax.set_title(titolo)
    salva_grafico(fig, nome_file)



def grafico_distribuzione_reparti(df):
    grafico_torta(df, 'reparto', 'numero_dipendenti', 'Distribuzione dipendenti per reparto', 'distribuzione_reparti.png')


def grafico_assunzioni(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    dati = df.dropna(subset=['anno', 'numero_assunzioni']).copy()
    if dati.empty:
        nessun_dato(ax)
    else:
        dati['anno'] = dati['anno'].astype(int)
        serie = dati.set_index('anno')['numero_assunzioni'].reindex(range(dati.anno.min(), dati.anno.max()+1), fill_value=0)
        ax.plot(serie.index, serie.values, marker='o', color='#3975A8')
        from matplotlib.ticker import MaxNLocator
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.yaxis.set_major_locator(MaxNLocator(integer=True))
        ax.set_ylim(bottom=0)
    ax.set(title='Assunzioni per anno', xlabel='Anno', ylabel='Numero assunzioni')
    ax.grid(alpha=.2)
    salva_grafico(fig, 'assunzioni_anno.png')


def grafico_combinato(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax2 = ax.twinx()
    if df.empty:
        nessun_dato(ax)
    else:
        ax.bar(df.reparto, pd.to_numeric(df.numero_dipendenti), color='#3975A8', label='Dipendenti')
        ax2.plot(df.reparto, pd.to_numeric(df.stipendio_medio, errors='coerce').astype(float), color='#B45309', marker='o', label='Stipendio medio')
        ax.legend(loc='upper left'); ax2.legend(loc='upper right')
    ax.set(title='Dipendenti e stipendio medio per reparto', ylabel='Numero dipendenti')
    ax2.set_ylabel('Stipendio medio (€)', color='#B45309')
    ax.tick_params(axis='x', rotation=25)
    salva_grafico(fig, 'dipendenti_stipendio_combinato.png')


def grafico_boxplot(df):
    fig, ax = plt.subplots(figsize=(10, 5))
    dati = df.copy(); dati['stipendio'] = pd.to_numeric(dati.stipendio, errors='coerce')
    dati = dati.dropna(subset=['stipendio', 'reparto'])
    if dati.empty:
        nessun_dato(ax)
    else:
        sns.boxplot(data=dati, x='reparto', y='stipendio', color='#83B4D8', ax=ax)
    ax.set(title='Distribuzione stipendi per reparto', xlabel='Reparto', ylabel='Stipendio (€)')
    ax.tick_params(axis='x', rotation=25)
    salva_grafico(fig, 'boxplot_stipendi.png')


def grafico_fasce_stipendio(df):
    grafico_torta(df, 'fascia_stipendio', 'numero_dipendenti', 'Fasce salariali rispetto alla media del reparto', 'fasce_stipendio.png')
