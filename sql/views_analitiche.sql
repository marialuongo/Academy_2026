#VIEW 1 – Statistiche per reparto
CREATE OR REPLACE VIEW vw_statistiche_reparti AS
SELECT
    p.id_dipartimento,
    p.reparto,
    COUNT(d.id) AS numero_dipendenti,
    ROUND(AVG(d.stipendio), 2) AS stipendio_medio,
    MAX(d.stipendio) AS stipendio_massimo,
    MIN(d.stipendio) AS stipendio_minimo,
    COALESCE(SUM(d.stipendio), 0) AS spesa_totale,
    ROUND(
        AVG(
            (CURRENT_DATE - d.data_di_assunzione) / 365
        ), 2
    ) AS anzianita_media_anni
FROM dipartimento p
LEFT JOIN dipendente d
    ON p.id_dipartimento = d.id_dipartimento
GROUP BY p.id_dipartimento, p.reparto;

SELECT *
FROM vw_statistiche_reparti;

# View 2- Trend delle assunzioni per anno
CREATE OR REPLACE VIEW vw_assunzioni_anno AS
SELECT
    EXTRACT(YEAR FROM data_di_assunzione)::INT AS anno,
    COUNT(*) AS numero_assunzioni
FROM dipendente
WHERE data_di_assunzione IS NOT NULL
GROUP BY EXTRACT(YEAR FROM data_di_assunzione);

SELECT *
FROM vw_assunzioni_anno
ORDER BY anno;

#VIEW 3 – Distribuzione per fasce di stipendio
CREATE OR REPLACE VIEW vw_fasce_stipendio AS
SELECT
    CASE
        WHEN d.stipendio IS NULL THEN 'Non indicato'
        WHEN d.stipendio < m.media_reparto THEN 'Al di sotto della media'
        WHEN d.stipendio = m.media_reparto THEN 'Nella media'
        WHEN d.stipendio > m.media_reparto THEN 'Sopra la media'
        ELSE 'Non classificabile'
    END AS fascia_stipendio,
    COUNT(*) AS numero_dipendenti
FROM dipendente d
LEFT JOIN (
    SELECT
        id_dipartimento,
        AVG(stipendio) AS media_reparto
    FROM dipendente
    GROUP BY id_dipartimento
) AS m
    ON d.id_dipartimento = m.id_dipartimento
GROUP BY 1;
SELECT *
FROM vw_fasce_stipendio;