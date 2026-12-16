
'''
Terminal:
wannashop - program

COMANDS:
#no args - wannashop
#tracked "arg" - show tracked product from 'agr' (id, adname, shop, tracked, creationdata
#shop - create new track (search, shops, creationdata)
#monitor - show all tracked products and it's historic
#untrack "arg" - remove the product in arg from Products.db
wmib (whatmayibuy) - show all products where medium ad price is below medium ad price from first scraping (not added bruh)
#scrap "arg" - scraps the arg if it's in Products.db
#browser - create browser in settings.json

Examples:
wannashop tracked
wannashop shop
wannashop untrack "RTX 3050"

Shop:
asks about product
asks about marketplaces
create tracker
end
'''


# All commands here
from importer import *
from functions import *
from Scraper.Amazon_USA import scrap_amazon_usa
from Scraper.Amazon_BR import scrap_amazon_br
from Scraper.Mercado_Livre import scrap_mercado_livre


# commands (idk what i am doing here)
def wannashop():
    setup_data()
    result = get_products()

    if not result:
        print("\nNo tracked products")
    else:
        print("\n == Wannashop ==")
        print(f"\nTracked Products:")
        for (adname, shop, tracked, creationdata) in result:
            print(f"  Product: {adname} | Marketplace(s): {shop} | Tracked: {tracked} | Creation Data: {creationdata}")

    print("Please use 'wannashop monitor' to see all infos about your tracked products and other stuff.")

def tracked(product):
    setup_data()
    cursor.execute("SELECT * FROM products WHERE adname = ?", (product,))
    row = cursor.fetchone()

    if not row:
        print(f"'{product}' not found.")
        return

    (id, adname, shop, tracked, creationdata) = row
    print(f"  ID: {id} | Product: {adname} | Marketplace(s): {shop} | Tracked: {tracked} | Creation Data: {creationdata}")   

def untrack(product):
    setup_data()
    cursor.execute("SELECT id FROM products WHERE adname = ?", (product,))
    row = cursor.fetchone()

    if not row:
        print(f"'{product}' not found.")
        return

    log_action("untrack", product)
    cursor.execute("DELETE FROM products WHERE adname = ?", (product,))
    conn.commit()
    print(f"'{product}' untracked.")

def browser():
    browser = get_browser()
    print("\nYour WebBrowser:")
    print(browser)

# ---
def shop():
    setup_data()
    browser = get_browser()
    # Welcome
    print("\n == Wannashop ==")
    print("\nYour WebBrowser:")
    print(browser)
    time.sleep(1)
    # Shop
    product = None
    marketplaces = None
    config = None

    while True:
        print("\n == Shop ==")
        print("1 - Select Product")
        print("2 - Select Marketplaces")
        print("3 - Configure Stuff")
        print("4 - Create your Ad!")
        print("5 - Exit")
        x = input("Select: ")

        #
        if x == "1":
            product = input("Enter your desired product: ")
            print(f"Product: {product}")
        
        #
        elif x == "2":
            VALID_MARKETS = ["Amazon_USA", "Amazon_BR", "Mercado_Livre"]
            
            while True:
                print("Available Marketplaces: Amazon (USA and BR) and Mercado Livre(BR), more infos in help")
                marketplaces = input("Enter marketplaces (ex: Amazon_USA | Amazon_BR): ").split("|")
                marketplaces = [m.strip() for m in marketplaces]
                marketplaces = [m.strip() for m in marketplaces if m.strip()]
                if not marketplaces:
                    print("Please enter something available.")
                    continue

                invalid = [m for m in marketplaces if m not in VALID_MARKETS]
                if not invalid:
                    break
                print(f"Refused: {', '.join(invalid)}")
                print(f"Options: {', '.join(VALID_MARKETS)}")

        #
        elif x == "3":
            print("wait a second... let's configure your price meta and filtering preferences (Actually it's a Beta ver. please ignore this ;-;)")
            config = "done"
            print("Configured.")
        
        #
        elif x == "4":
            if not product or not marketplaces or not config:
                print("Finish the other steps first.")
                continue
            # database insert
            cursor.execute(
                "INSERT INTO products (adname, shop, tracked, creationdata) VALUES (?, ?, 'True', ?)",
                (product, ", ".join(marketplaces), date.today().strftime("%d/%m/%Y"))
            )
            conn.commit()
            historic()
            print(f"'{product}' sucess!")
            break
        
        #
        elif x == "5":
            print("Aborted.")
            break
    
        #
        else:
            print("Invalid option.")   
# ---

#
def monitor():
    setup_data()
    browser = get_browser()
    result = get_products()

    print("\n == Monitor ==")
    print("\n Your WebBrowser:")
    print(browser)
    if not result:
        print("\nNo tracked products")
    else:
        print("\n Your tracked Products:")
        for (id, adname, shop, tracked, creationdata) in result:
            print(f"  ID: {id} | Product: {adname} | Marketplace(s): {shop} | Tracked: {tracked} | Creation Data: {creationdata}")

#
MARKET_URLS = {
    "Amazon_USA": "https://www.amazon.com/s?k={}",
    "Amazon_BR": "https://www.amazon.com.br/s?k={}",
    "Mercado_Livre": "https://www.mercadolivre.com.br/?as_word={}",
}

# Get product name and select it in products.db, honestly, idk
def scrap(product):
    setup_data()

    cursor.execute(
        "SELECT id, shop FROM products WHERE adname = ?",
        (product,)
    )
    row = cursor.fetchone()

    if not row:
        print(f"'{product}' not found.")
        return

    id, shop = row
    marketplaces = shop.split(", ")

    for marketplace in marketplaces:
        if marketplace == "Amazon_USA":
            scrap_amazon_usa(product)

        elif marketplace == "Amazon_BR":
            scrap_amazon_br(product)

        elif marketplace == "Mercado_Livre":
            scrap_mercado_livre(product)

        else:
            print(f"Unknown marketplace: {marketplace}")

# I like cats (every # here are just jokes I make while coding, please just ignore)
