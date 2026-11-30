from gestionale import menu as menu_sql


def menu():
    while True:
        print("\n===== GESTIONALE DIPENDENTI V0.9 =====")
        print("1. Gestione dipendenti (SQL)")
        print("2. Gestione dipendenti (Pandas)")
        print("3. ETL e Data Visualization")
        print("0. Esci")
        scelta = input("Scelta: ").strip()
        if scelta == "1":
            menu_sql()
        elif scelta == "2":
            from gestionale_pandas import menu_pandas
            menu_pandas()
        elif scelta == "3":
            from gestionale_etl import menu_etl_visualizzazione
            menu_etl_visualizzazione()
        elif scelta == "0":
            print("Arrivederci!")
            break
        else:
            print("Scelta non valida.")


if __name__ == "__main__":
    menu()
