import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

ROOT = Path(__file__).resolve().parents[1]


def crea_engine():
    load_dotenv(ROOT / '.env')

    parametri = ['DB_HOST', 'DB_PORT', 'DB_NAME', 'DB_USER', 'DB_PASSWORD']
    mancanti = [nome for nome in parametri if not os.getenv(nome)]
    if mancanti:
        raise ValueError('Parametri mancanti nel file .env: ' + ', '.join(mancanti))

    url = URL.create(
        drivername='postgresql+psycopg2',
        username=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        host=os.getenv('DB_HOST'),
        port=int(os.getenv('DB_PORT')),
        database=os.getenv('DB_NAME')
    )
    return create_engine(url)
