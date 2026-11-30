from pathlib import Path
from funzioni_etl import NOME_FILE, esegui_etl
from sqlalchemy.exc import SQLAlchemyError


def menu_etl():
    print("\n===== IMPORTAZIONE DATI - ETL =====")
    # Mostra i file presenti nella cartella del progetto.
    files = sorted(p for p in NOME_FILE.parent.iterdir()
                   if p.is_file() and p.suffix.lower() in [".csv", ".xlsx", ".xls"]
                   and not p.name.startswith("~$"))
    for i, file in enumerate(files, start=1):
        print(f"{i}. {file.name}")
    print("Oppure digita il percorso di un file CSV o Excel.")
    print("0. Torna al menu principale")
    scelta = input("Seleziona file o percorso: ").strip().strip('"').strip("'")
    if scelta == "0":
        return
    try:
        if scelta.isdigit():
            indice = int(scelta) - 1
            if not 0 <= indice < len(files):
                print("Scelta non valida.")
                return
            percorso = files[indice]
        elif not scelta:
            percorso = NOME_FILE
        else:
            percorso = Path(scelta).expanduser()
        esegui_etl(percorso)
    except (OSError, ValueError, ImportError, SQLAlchemyError) as errore:
        print("Errore ETL:", errore)
    except (KeyboardInterrupt, EOFError):
        print("\nImportazione interrotta.")


if __name__ == "__main__":
    menu_etl()
