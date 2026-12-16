
from importer import *
CONFIG_PATH = Path(__file__).resolve().parent.parent.parent / "Config" / "settings.json"
HISTORIC_PATH = Path(__file__).resolve().parent.parent.parent / "Data" / "historic.json"

# Sqlite Conection
conn = sqlite3.connect("Data/Products.db")
cursor = conn.cursor()
conn.commit()

# Setup
def setup_data():
    cursor.execute('''CREATE TABLE IF NOT EXISTS products (
                    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                    adname TEXT NOT NULL DEFAULT 'N/A',
                    shop TEXT NOT NULL DEFAULT 'N/A',
                    tracked TEXT NOT NULL DEFAULT 'False',
                    creationdata TEXT NOT NULL DEFAULT 'Unknown'
    )''')
    conn.commit()

# This function gets the browser in configs and returns the webdriver with headless arg
def initialize_browser(browser):

    # Chrome
    if browser.lower() == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        driver = webdriver.Chrome(options=options)

    # Firefox Mozilla
    elif browser.lower() == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)

    # Microtrash Edge
    elif browser.lower() == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--headless")
        driver = webdriver.Edge(options=options)

    # RETURNS DRIVER LOL
    return driver

# Ables user to switch browser in configs (Chrome, Firefox and Edge)
def switch_browser():

    browsers = {
        "1": "chrome",
        "2": "firefox",
        "3": "edge"
    }

    print("\nChoose your browser:")
    print("[1] Google Chrome")
    print("[2] Firefox")
    print("[3] Microsoft Edge")

    while True:
        choice = input("Browser: ")

        if choice in browsers:
            browser = browsers[choice]
            break

        print("Invalid selection.")

    # Problem Handling
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(CONFIG_PATH, "w") as file:
        json.dump({"browser": browser}, file, indent=4)

    return browser

# Gets browser and returns the webdriver for main.py
def get_browser():
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "r") as file:
            content = file.read().strip()
        if content:
            settings = json.loads(content)
            if settings.get("browser"):
                return settings["browser"]
        else:
            print("Config vazio, escolhendo browser...")
    else:
        print("No settings.json in Config folder, please try running switch browser.")

    return switch_browser()

# Gets * from Products.db
def get_products():
    cursor.execute("SELECT id, adname, shop, tracked, creationdata FROM products")
    products = cursor.fetchall()
    return products

# Adds stuff to historic.json
def historic():
    cursor.execute("SELECT id, adname, shop, tracked, creationdata FROM products")
    rows = cursor.fetchall()

    data = [
        {
            "id": r[0],
            "adname": r[1],
            "shop": r[2],
            "tracked": r[3],
            "creationdata": r[4]
        }
        for r in rows
    ]

    with open(HISTORIC_PATH, "w") as f:
        json.dump(data, f, indent=4)

# It's not what u think
def historic_delete():
    cursor.execute("SELECT id, adname, shop, tracked, creationdata FROM products")
    rows = cursor.fetchall()

    data = [
        {
            "id": r[0],
            "adname": r[1],
            "shop": r[2],
            "tracked": r[3],
            "creationdata": r[4]
        }
        for r in rows
    ]

    with open(HISTORIC_PATH, "w") as f:
        json.dump(data, f, indent=4)

# Delete log in historic.json
def log_action(action, product):
    entry = {
        "action": action,
        "product": product,
        "date": datetime.now().strftime("%d/%m/%Y %H:%M")
    }

    if HISTORIC_PATH.exists():
        with open(HISTORIC_PATH, "r") as f:
            settings = json.load(f)
    else:
        settings = {}

    if "log" not in settings:
        settings["log"] = []

    settings["log"].append(entry)

    with open(HISTORIC_PATH, "w") as f:
        json.dump(settings, f, indent=4)
 