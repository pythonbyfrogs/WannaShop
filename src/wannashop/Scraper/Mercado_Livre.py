
from importer import *

def scrap_mercado_livre(driver, search):
    Product_names = []
    Product_prices = []

    # Loop for 5 pages and URL maker
    for page in range(1, 6):
        url = f"https://www.mercadolivre.com.br/?as_word={urllib.parse.quote(search)}&page={page}"
        driver.get(url)
        time.sleep(3)
        print(f"Scraping: {url}")

        items = driver.find_elements(By.CSS_SELECTOR, "li.ui-search-layout__item")

        for item in items:
            # Name
            name_el = item.find_elements(By.CSS_SELECTOR, "h2.ui-search-item__title, a.ui-search-item__group__element.ui-search-link")
            name = name_el[0].text.strip() if name_el else "N/A"

            # Price
            whole_el = item.find_elements(By.CSS_SELECTOR, "span.andes-money-amount__fraction")
            frac_el = item.find_elements(By.CSS_SELECTOR, "span.andes-money-amount__cents")

            # Filtering
            whole = whole_el[0].text.strip() if whole_el else ""
            fraction = frac_el[0].text.strip() if frac_el else ""

            price = whole + "," + fraction if whole and fraction else "N/A"

            Product_names.append(name)
            Product_prices.append(price)

    # Returns stuff
    return Product_names, Product_prices
