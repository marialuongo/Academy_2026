import psycopg2



def connetti_database():
    return psycopg2.connect(
        host='localhost', database='Dati', user='postgres',
        password='', port=5432
    )
