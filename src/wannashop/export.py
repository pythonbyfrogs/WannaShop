
from importer import datetime, pandas as pd, Path

def save_results(all_data, product):
    BASE_DIR = Path(__file__).resolve().parent.parent.parent
    data_folder = BASE_DIR / "Dataframes"
    data_folder.mkdir(exist_ok=True)
    date = datetime.now().strftime("%Y-%m-%d")

    dataframe = pd.DataFrame(all_data)

    print("\nChoose the export format:")
    print("1 - CSV")
    print("2 - Excel (.xlsx)")
    choice = input("Your choice (1/2): ").strip()

    if choice == "1":
        path = data_folder / f"{product}_{date}.csv"
        dataframe.to_csv(path, index=False, sep=";", encoding="utf-8-sig")
        print(f"{path.name}")

    elif choice == "2":
        path = data_folder / f"{product}_{date}.xlsx"
        dataframe.to_excel(path, index=False)
        print(f"{path.name}")

    else:
        print("\nInvalid option. No file was exported.")
 