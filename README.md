# Gestionale Dipendenti – Academy Data & AI

## 1. Descrizione del progetto

Il progetto consiste nello sviluppo di un sistema gestionale per l'amministrazione e l'analisi dei dati dei dipendenti, realizzato nell'ambito dell'Academy Data & AI.

L'applicazione integra funzionalità di gestione dei dati, database relazionali, Data Engineering, Data Analysis, Data Visualization e AI Generativa, accessibili attraverso un menu interattivo.

L'obiettivo è realizzare un flusso integrato che permetta di acquisire, validare, archiviare, analizzare e interrogare i dati aziendali, utilizzando PostgreSQL come fonte centralizzata delle informazioni.

A completamento del gestionale, il progetto comprende notebook Jupyter dedicati alla pipeline ETL, all'analisi esplorativa dei dati (EDA) e al Machine Learning. Quest'ultimo prevede l'addestramento, la valutazione e il confronto di tre modelli di classificazione, utilizzando i dati presenti nel database PostgreSQL.

Il progetto adotta una struttura modulare, favorendo la separazione delle responsabilità, il riutilizzo delle funzioni, la manutenibilità del codice e l'integrazione di nuove funzionalità.

Il repository raccoglie inoltre le versioni iniziali del gestionale e attività di approfondimento dedicate al Deep Learning, indipendenti dall'applicazione principale.

## 2. Tecnologie utilizzate

| Tecnologia | Utilizzo |
|---|---|
| Python | Sviluppo del gestionale e delle funzionalità applicative |
| PostgreSQL | Archiviazione e gestione dei dati relazionali |
| SQL | Interrogazioni, JOIN, aggregazioni e VIEW |
| Psycopg2 | Connessione ed esecuzione delle query SQL |
| SQLAlchemy | Gestione delle connessioni e delle transazioni |
| Pandas | Manipolazione, trasformazione e analisi dei dati |
| NumPy | Calcolo delle statistiche descrittive |
| Matplotlib | Data Visualization |
| Seaborn | Visualizzazione statistica dei dati |
| Scikit-learn | Addestramento e valutazione dei modelli ML |
| Jupyter Notebook | Analisi esplorativa, ETL e Machine Learning |
| OpenAI API | Generazione di query SQL tramite linguaggio naturale |
| SQLGlot | Analisi e controllo delle query SQL generate dall'AI |
| Python-dotenv | Gestione delle variabili d'ambiente |
| Git e GitHub | Versionamento del codice e documentazione |

## 3. Installazione e configurazione

### 3.1 Clonazione del repository

```powershell
git clone https://github.com/marialuongo/Academy_2026.git
cd Academy_2026
```

### 3.2 Creazione dell'ambiente virtuale

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3.3 Installazione delle dipendenze

```powershell
pip install -r requirements.txt
```

### 3.4 Configurazione del database

Copiare il file `.env.example` e rinominarlo `.env`.

Configurare i parametri di connessione a PostgreSQL:

- `DB_HOST`: indirizzo del server.
- `DB_PORT`: porta di connessione.
- `DB_NAME`: nome del database.
- `DB_USER`: utente PostgreSQL.
- `DB_PASSWORD`: password dell'utente.

In caso di un nuovo database:

1. Creare il database PostgreSQL.
2. Eseguire `sql/creazione_tabelle.sql`.
3. Popolare la tabella dei dipartimenti prima dell'inserimento o dell'importazione dei dipendenti.
4. Eseguire `sql/views_analitiche.sql` per creare le VIEW analitiche.

Gli script SQL possono essere eseguiti tramite DBeaver.

### 3.5 Configurazione dell'AI Generativa

Per utilizzare l'assistente AI, configurare nel file `.env`:

- `OPENAI_API_KEY`: chiave API OpenAI.
- `OPENAI_MODEL`: modello utilizzato per generare le query SQL.
- `DB_AI_USER`: utente PostgreSQL dedicato alla sola lettura.
- `DB_AI_PASSWORD`: password dell'utente dedicato.

Configurare i permessi dell'utente tramite lo script `sql/solo_lettura_ai.sql`.

### 3.6 Configurazione della pipeline ETL

Il file `config/configuratore.csv` contiene i percorsi relativi alla radice del progetto, utilizzati per l'importazione, l'elaborazione e l'esportazione dei dati.

### 3.7 Avvio del gestionale

```powershell
python main.py
```

### 3.8 Avvio dei notebook Jupyter

```powershell
jupyter notebook
```

I notebook sono disponibili nella cartella `notebooks/`.

## 4. Struttura del progetto

- `main.py`: punto di ingresso dell'applicazione, gestione del menu e coordinamento delle funzionalità.
- `src/configurazione.py`: lettura del file CSV di configurazione.
- `src/connessione.py`: gestione condivisa della connessione al database PostgreSQL.
- `src/gestionale.py`: inserimento dei dipendenti, ricerca per cognome tramite query parametrizzate ed esportazione CSV.
- `src/funzioni_validazione.py`: normalizzazione e validazione dei dati, condivise tra inserimento manuale e pipeline ETL.
- `src/funzioni_etl.py`: selezione delle fonti, estrazione, concatenazione, trasformazione, controllo dei duplicati, merge, caricamento, gestione degli scarti e verifica finale.
- `src/funzioni_analisi.py`: analisi descrittiva (EDA) mediante Pandas e NumPy.
- `src/funzioni_visualizzazione.py`: generazione dei cinque grafici a partire dai dati PostgreSQL.
- `src/funzioni_ai.py`: integrazione con le API OpenAI, generazione e controllo delle query SQL, esecuzione su PostgreSQL e interazione con l'utente.
- `config/`: configurazione dei percorsi utilizzati dall'applicazione.
- `sql/`: script per la creazione delle tabelle, delle VIEW analitiche, delle query di controllo e dei permessi di sola lettura per l'assistente AI.
- `data/`: fonti di dati eterogenee nei formati CSV, Excel e JSON.
- `output/`: grafici, report ETL, report ML, dati puliti, scarti ed esportazioni CSV.
- `.env.example`: modello per la configurazione delle variabili d'ambiente.
- `.gitignore`: regole di esclusione dei file dal versionamento.
- `requirements.txt`: dipendenze Python necessarie all'esecuzione del progetto.
- `README.md`: documentazione del progetto.
- `notebooks/`: notebook Jupyter dedicati alla pipeline ETL, all'analisi esplorativa e al Machine Learning.
- `approfondimenti/`: notebook Jupyter dedicati al Deep Learning indipendenti dal gestionale.
- `versioni_precedenti/`: versioni precedenti del gestionale. 

## 5. Database relazionale

PostgreSQL rappresenta la fonte dei dati utilizzati dalle diverse componenti dell'applicazione.

Il database comprende le seguenti tabelle:

| Tabella | Descrizione |
|---|---|
| dipendente | Informazioni anagrafiche e professionali dei dipendenti |
| dipartimento | Reparti aziendali, sedi e budget |
| prodotto | Informazioni sui prodotti aziendali |

Le relazioni tra le tabelle sono gestite mediante chiavi primarie e chiavi esterne.

### VIEW analitiche

Per centralizzare e riutilizzare le interrogazioni statistiche sono state realizzate tre VIEW:

- `vw_statistiche_reparti`: numero di dipendenti, statistiche salariali, spesa complessiva e anzianità media per reparto.
- `vw_assunzioni_anno`: distribuzione delle assunzioni per anno.
- `vw_fasce_stipendio`: distribuzione dei dipendenti rispetto allo stipendio medio del proprio reparto.

Le VIEW supportano le funzionalità di analisi e visualizzazione senza duplicare le interrogazioni SQL.

## 6. Funzionalità del gestionale

Il programma mette a disposizione un menu interattivo:

```
===== GESTIONALE DIPENDENTI =====

1. Inserisci uno o più dipendenti
2. Cerca dipendente per cognome
3. ETL e Data Visualization
4. EDA
5. Assistente AI
6. Esporta dipendenti in CSV
0. Esci
```

### 6.1 Inserimento dei dipendenti

Consente l'inserimento manuale di uno o più dipendenti.

Il programma effettua controlli sui seguenti campi:

- Nome e cognome: lettere, anche accentate, spazi, apostrofi e trattini.
- Email: formato e unicità.
- Dipartimento: verifica della presenza del reparto nel database.
- Data di assunzione: validazione del formato.
- Stipendio: validazione del valore numerico.

Prima del salvataggio viene mostrato un riepilogo dei dati inseriti e richiesta la conferma dell'utente.

Ogni dipendente confermato viene registrato in PostgreSQL.

### 6.2 Ricerca per cognome

Consente di ricercare i dipendenti tramite il cognome e visualizzare le relative informazioni. La ricerca utilizza query SQL parametrizzate.

### 6.3 Pipeline ETL e Data Visualization

Consente di importare una o più fonti di dati contemporaneamente, elaborarle e caricarle nel database. Permette inoltre di generare i grafici utilizzando i dati già presenti in PostgreSQL oppure dopo un nuovo caricamento.

### 6.4 EDA

Consente di effettuare analisi statistiche descrittive sia a livello aziendale sia per singolo dipartimento, utilizzando Pandas e NumPy.

### 6.5 Assistente AI

Permette di interrogare il database PostgreSQL attraverso domande formulate in linguaggio naturale. Le query SQL vengono generate tramite le API OpenAI, sottoposte a controlli e presentate all'utente prima dell'esecuzione in sola lettura.

### 6.6 Esportazione CSV

Consente di esportare i dati dei dipendenti presenti nel database PostgreSQL in formato CSV, includendo le informazioni relative al dipartimento di appartenenza.

## 7. Pipeline ETL

La pipeline implementa un processo di Data Ingestion multifonte articolato nelle tre fasi principali: Extract, Transform e Load.

### Extract

- Selezione delle fonti CSV, Excel e JSON.
- Lettura dei dati mediante Pandas.
- Controllo delle colonne.
- Concatenazione delle fonti.
- Tracciamento della provenienza dei record.

### Transform

- Pulizia e normalizzazione dei dati.
- Validazione dei campi.
- Gestione dei valori mancanti.
- Individuazione dei duplicati.
- Identificazione dei record con informazioni contrastanti.
- Associazione dei dipartimenti tramite confronto con PostgreSQL.
- Verifica delle email già presenti nel database.
- Separazione dei record validi e degli scarti.

### Load

- Esportazione dei dati puliti e degli scarti.
- Generazione del report ETL.
- Richiesta di conferma all'utente.
- Caricamento nel database in modalità append.
- Verifica del numero di record inseriti.
- Rollback automatico della transazione in caso di errore.

Il processo preserva i dati già presenti nel database e consente di monitorare la qualità delle informazioni importate.

## 8. Data Analysis

L'analisi esplorativa dei dati viene effettuata mediante Pandas e NumPy.

Le principali analisi comprendono:

- Numero di dipendenti.
- Stipendio medio.
- Mediana degli stipendi.
- Stipendio minimo e massimo.
- Deviazione standard.
- Varianza.
- Spesa complessiva per gli stipendi.
- Anzianità media dei dipendenti.
- Identificazione dei dipendenti con stipendio minimo e massimo.

Le statistiche possono essere calcolate sull'intera popolazione aziendale oppure su uno specifico dipartimento.

Il notebook `notebooks/analisi_esplorativa.ipynb` documenta le principali fasi dell'Exploratory Data Analysis (EDA).

## 9. Data Visualization

La visualizzazione dei dati viene realizzata attraverso Matplotlib e Seaborn, utilizzando i dati PostgreSQL e le VIEW analitiche.

### Distribuzione dei dipendenti per reparto

Pie chart che rappresenta la distribuzione del personale nei diversi dipartimenti.

### Assunzioni per anno

Line chart che rappresenta l'andamento temporale delle assunzioni.

### Numero di dipendenti e stipendio medio

Grafico a doppio asse che permette di confrontare la numerosità dei dipartimenti e il relativo stipendio medio.

### Distribuzione degli stipendi

Boxplot utilizzato per analizzare la distribuzione salariale, la variabilità e gli eventuali valori anomali.

### Fasce salariali

Pie chart che rappresenta la distribuzione dei dipendenti rispetto allo stipendio medio del proprio reparto.

I grafici vengono salvati in formato PNG nella cartella `output/grafici/`.

## 10. Machine Learning

Il progetto integra un'attività di Machine Learning supervisionato finalizzata alla classificazione dei dipendenti in base alla posizione del loro stipendio rispetto alla mediana salariale di riferimento.

### Preparazione dei dati

- Estrazione dei dati da PostgreSQL.
- Controllo e gestione dei valori mancanti.
- Calcolo dell'anzianità aziendale.
- Codifica delle variabili categoriche mediante One-Hot Encoding.
- Separazione dei dati in training set e test set.

### Feature

- Dipartimento di appartenenza.
- Anzianità aziendale.

### Target

Variabile binaria:

- Classe 0: stipendio inferiore o uguale alla mediana di riferimento.
- Classe 1: stipendio superiore alla mediana di riferimento.

La mediana di riferimento viene calcolata sul training set per evitare che le informazioni del test set influenzino la costruzione del target.

### Modelli utilizzati

- Logistic Regression.
- Decision Tree.
- Random Forest.

### Valutazione dei modelli

Le prestazioni vengono analizzate mediante:

- Accuracy.
- Precision.
- Recall.
- F1-score.
- Confusion Matrix.
- Classification Report.

I risultati vengono confrontati per valutare le prestazioni dei diversi algoritmi sul dataset disponibile.

Il notebook `notebooks/machine_learning.ipynb` documenta le fasi di preparazione, addestramento, previsione e valutazione.

I risultati e il report di confronto vengono salvati nella cartella `output/ml/`.

## 11. AI Generativa

L'assistente AI integra un modello linguistico attraverso le API OpenAI per convertire le domande dell'utente in interrogazioni SQL.

Il processo è articolato nelle seguenti fasi:

1. Acquisizione della domanda in linguaggio naturale.
2. Costruzione del prompt contenente lo schema del database e le istruzioni.
3. Generazione della query SQL.
4. Controllo sintattico e delle istruzioni consentite.
5. Visualizzazione della query generata.
6. Richiesta di conferma all'utente.
7. Esecuzione tramite un utente PostgreSQL dedicato alla sola lettura.
8. Visualizzazione dei risultati mediante Pandas.

Esempi di domande:

- Quanti dipendenti lavorano in ogni reparto?
- Qual è lo stipendio medio per dipartimento?
- Quale reparto ha il maggior numero di dipendenti?
- Quanti dipendenti sono stati assunti per anno?
- Qual è la spesa complessiva per gli stipendi?

L'integrazione permette di interrogare i dati aziendali anche senza conoscere direttamente il linguaggio SQL.

## 12. Notebook Jupyter

| Notebook | Contenuto |
|---|---|
| `pipeline_etl.ipynb` | Documentazione ed esecuzione delle fasi della pipeline ETL multifonte |
| `analisi_esplorativa.ipynb` | Analisi esplorativa, statistiche descrittive e Data Visualization |
| `machine_learning.ipynb` | Preparazione dei dati, addestramento, valutazione e confronto dei modelli |

## 13. Sicurezza e integrità dei dati

Il progetto adotta diverse misure per proteggere le credenziali e preservare l'integrità delle informazioni:

- Utilizzo del file `.env` per la gestione delle credenziali PostgreSQL e della chiave API OpenAI.
- Esclusione del file `.env` dal repository Git.
- Utilizzo di query parametrizzate per le interrogazioni che ricevono input dall'utente.
- Validazione e normalizzazione dei dati.
- Controllo dei duplicati.
- Gestione delle transazioni e rollback in caso di errore durante il caricamento ETL.
- Controllo delle query SQL generate dall'AI.
- Utilizzo di un utente PostgreSQL dedicato alla sola lettura per l'assistente AI.
- Esclusione dal versionamento delle esportazioni e dei file contenenti dati riservati.

## 14. Versionamento e versioni iniziali (primi nove giorni)

La cartella versioni_precedenti/ raccoglie le versioni iniziali del gestionale, sviluppate durante i primi nove giorni dell'Academy, e documenta la progressiva evoluzione del codice, della struttura progettuale e delle funzionalità implementate.

Per motivi di sicurezza, le password utilizzate per la connessione al database sono state rimosse dal codice sorgente delle versioni precedenti.

Tali versioni sono conservate esclusivamente a scopo didattico e documentale, non sono immediatamente eseguibili senza un'adeguata configurazione delle credenziali e non sono necessarie per l'esecuzione della versione finale del gestionale.

## 15. Sviluppi futuri

Possibili evoluzioni del progetto:

- Realizzazione di un'interfaccia grafica mediante Streamlit.
- Sviluppo di API REST tramite FastAPI.
- Creazione di dashboard interattive con Power BI.
- Approfondimento delle query SQL avanzate.
- Migrazione del database verso servizi cloud.
- Automazione delle pipeline ETL.
- Estensione delle funzionalità dell'assistente AI.

## 16. Approfondimenti e attività aggiuntive

La cartella `approfondimenti/` contiene attività formative complementari al project work principale, dedicate al Deep Learning e alla classificazione mediante reti neurali.

In particolare, sono presenti due notebook Jupyter:

- Convolutional Neural Network (CNN): classificazione multiclasse delle immagini del dataset Fashion-MNIST mediante una rete neurale convoluzionale.

- Artificial Neural Network (ANN): classificazione multiclasse delle specie di fiori del dataset Iris mediante una rete neurale artificiale completamente connessa, con funzione di attivazione Softmax nello strato di output e Categorical Cross-Entropy come funzione di loss.

Entrambe le attività comprendono la preparazione dei dati, la definizione dell'architettura della rete neurale, l'addestramento, la Cross-Validation a cinque fold e la valutazione delle prestazioni mediante Accuracy, Precision, Recall e F1-score. Sono inoltre presenti matrici di confusione, Classification Report e grafici per l'analisi delle prestazioni dei modelli.

Per l'esecuzione di questi notebook sono necessarie ulteriori librerie Python: TensorFlow, Keras e scikit-image, oltre alle librerie già utilizzate nel project work principale.

Le attività contenute nella cartella `approfondimenti/` sono indipendenti dal Gestionale Dipendenti e non sono necessarie per la sua esecuzione. Analogamente, i notebook presenti nella cartella notebooks/, pur essendo parte integrante del project work, possono essere eseguiti separatamente dall'applicazione principale.

## 17. Conclusioni

Il progetto rappresenta un esempio di integrazione delle principali competenze acquisite durante l'Academy Data & AI.
Attraverso un'unica applicazione vengono collegati processi di acquisizione, validazione, archiviazione, trasformazione, analisi, visualizzazione e interrogazione intelligente dei dati.