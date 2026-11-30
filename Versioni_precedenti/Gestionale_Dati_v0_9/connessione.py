import psycopg2



def connetti_database():
    return psycopg2.connect(
        host='localhost', database='Dati', user='postgres',
        password='Corso2026', port=5432
    )
