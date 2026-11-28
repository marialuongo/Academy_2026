import re
from datetime import datetime
import pandas as pd
from decimal import Decimal, InvalidOperation

CAMPI = ['nome','cognome','email','data_di_assunzione','stipendio','reparto']
CAMPI_SQL = ['nome','cognome','email','data_di_assunzione','stipendio','id_dipartimento']

def pulisci_testo(valore):
    return '' if pd.isna(valore) else str(valore).strip().capitalize()

def valida_nome(valore):
    return bool(valore) and len(valore) <= 100 and any(c.isalpha() for c in valore) and all(c.isalpha() or c in " -’'" for c in valore)

def valida_email(valore):
    return len(valore) <= 50 and bool(re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', valore))

def valida_stipendio(valore):
    if pd.isna(valore) or not str(valore).strip():
        return None
    testo = str(valore).replace('€','').replace(' ','').strip()
    if ',' in testo:
        if not re.fullmatch(r'[+-]?(?:\d+|\d{1,3}(?:\.\d{3})+),\d{1,2}', testo):
            raise ValueError('Stipendio non numerico')
        testo = testo.replace('.','').replace(',','.')
    elif re.fullmatch(r'[+-]?\d{1,3}(?:\.\d{3})+', testo):
        testo = testo.replace('.','')
    try:
        numero = Decimal(testo)
        if not numero.is_finite() or not 0 <= numero <= Decimal('99999999.99'):
            raise ValueError('Stipendio fuori intervallo')
        return numero.quantize(Decimal('0.01'))
    except InvalidOperation:
        raise ValueError('Stipendio mancante o non numerico') from None

def valida_data(valore):
    if not valore:
        return None
    for formato in ['%Y-%m-%d','%d/%m/%Y','%d-%m-%Y','%d.%m.%Y','%Y/%m/%d','%Y-%m-%d %H:%M:%S']:
        try:
            return datetime.strptime(valore, formato).date()
        except ValueError:
            pass
    raise ValueError('Data non valida')

def valida_dipendente(riga):
    dati = {campo:pulisci_testo(riga[campo]) for campo in CAMPI}
    dati['email'] = dati['email'].lower()
    dati['reparto'] = ' '.join(dati['reparto'].split())
    motivi = []
    for campo in ['nome','cognome','email','reparto']:
        if not dati[campo]: motivi.append(campo + ' mancante')
    for campo in ['nome','cognome']:
        if dati[campo] and not valida_nome(dati[campo]): motivi.append(campo + ' non valido')
    if dati['email'] and not valida_email(dati['email']): motivi.append('Email non valida')
    try: dati['stipendio'] = valida_stipendio(dati['stipendio'])
    except ValueError as errore: motivi.append(str(errore))
    try: dati['data_di_assunzione'] = valida_data(dati['data_di_assunzione'])
    except ValueError as errore: motivi.append(str(errore))
    return dati, motivi
