#Creazione solo lettura per utente AI

CREATE ROLE assistente_ai LOGIN
PASSWORD 'Billy';

GRANT CONNECT ON DATABASE "Dati"
TO assistente_ai;

GRANT USAGE ON SCHEMA public
TO assistente_ai;

GRANT SELECT (
    id,
    nome,
    cognome,
    data_di_assunzione,
    stipendio,
    id_dipartimento
)
ON dipendente TO assistente_ai;

GRANT SELECT ON dipartimento
TO assistente_ai;

ALTER ROLE assistente_ai
SET default_transaction_read_only = on;
