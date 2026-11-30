# Gestionale Dipendenti  — Giorno 10

## Avvio (Visual Studio Code)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```
Connessione al database: copiare il file .env.example, rinominarlo .env e configurare i parametri di connessione a PostgreSQL (DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD). Il file .env è escluso dal repository per motivi di sicurezza.
Connessione OpenAI API: configurare nel file .env la chiave API (OPENAI_API_KEY) e il modello AI (OPENAI_MODEL) utilizzato per la generazione delle query SQL.
Accesso AI al database: configurare un utente PostgreSQL dedicato alla sola lettura, specificando le credenziali DB_AI_USER e DB_AI_PASSWORD nel file .env.
Sicurezza: il file .env è escluso dal repository Git per proteggere le credenziali del database e la chiave API OpenAI.
Configurazione ETL: il file config/configuratore.csv contiene i percorsi relativi alla radice del progetto, utilizzati per l'importazione e l'esportazione dei dati.
Database: in caso di un nuovo database, eseguire sql/creazione_tabelle.sql e popolare la tabella dei dipartimenti prima dell'importazione.
VIEW SQL: eseguire sql/views_analitiche.sql in DBeaver se le tre VIEW analitiche non sono già presenti nel database.

## Struttura

- `main.py`: menu e sequenza ETL.
- `src/configurazione.py`: lettura CSV di configurazione.
- `src/connessione.py`: connessione al DB, condiviso.
- `src/gestionale.py`: inserimento e ricerca per cognome con query parametrizzate.
- `src/funzioni_validazione.py`: controlli per verificare il corretto inseriemnto dei dati.
- `src/funzioni_etl.py`: selezione fonti, concat, pulizia, merge, append, scarti e verifica.
- `src/funzioni_analisi.py`: analisi statistiche con Pandas e NumPy.
- `src/funzioni_visualizzazione.py`: cinque grafici da PostgreSQL.
- `src/funzioni_ai.py`: connessione alle API OpenAI, generazione SQL tramite AI, controllo della query generata, esecuzione su PostgreSQL, interazione con l'utente.
- `sql/`: creazione tabelle, VIEW, permesso di solo-lettura per ai.
- `data/`: fondi di dati eterogenea(excel, json,csv)
- `output/`: grafici, reportistica (ml e etl), dati puliti e dati sporchi.
- `notebooks/`: notebook Jupyter dedicati all'analisi esplorativa con numpy e pandas, alla pipeline ETL multifonte ed infine al Machine Learning, con preparazione dei dati, addestramento, valutazione e confronto dei modelli di classificazione (Logistic Regression, Decision Tree e Random Forest).

## Usabilità

1. Inserisci uno o più dipendenti: il programma controlla nome e cognome (lettere anche accentate, spazi, apostrofi, trattini), email (formato e unicità), reparto presente in SQL, data e stipendio. Ogni dipendente confermato viene inserito in PostgreSQL.
2. Cerca per cognome: cerca un dipendente tramite il suo cognome e se lo trova mostra il suo profilo.
3. ETL e data visualization: pipeline di Data Ingestion multifonte (CSV, Excel e JSON), con possibilità di importare una o più fonti contemporaneamente. Estrazione, concatenazione, pulizia, normalizzazione e validazione dei dati. Controllo dei duplicati, gestione dei valori mancanti e associazione dei dipartimenti tramite confronto con il database. Esportazione dei dati puliti, degli scarti e del report ETL. Caricamento in modalità append previa conferma, con verifica del numero di record inseriti e rollback automatico in caso di errore. Inoltre, genera cinque PNG direttamente dal DB o dopo un caricamento: pie chart della distribuzione dei dipendenti per reparto, line chart delle assunzioni per anno, grafico a doppio asse dipendenti/stipendio medio, boxplot degli stipendi e pie chart delle fasce salariali. 
4. Statistiche: statistiche con numpy sia a livello generale che per ogni singolo reparto.
5. Assistente AI: integrazione delle API OpenAI per interrogare il database PostgreSQL attraverso il linguaggio naturale. Generazione automatica delle query SQL tramite Prompt Engineering, controllo delle istruzioni, conferma dell'utente ed esecuzione in sola lettura con psycopg2. Visualizzazione dei risultati tramite Pandas e gestione sicura della chiave API attraverso il file `.env`.
6. Esporta dipendenti in CSV: connessione al DB ed esportazione dati in csv.

