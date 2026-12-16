
from functions import get_browser, initialize_browser, MARKET_URLS
from Scraper.Amazon_USA import scrap_amazon_usa
from Scraper.Amazon_BR import scrap_amazon_br
from Scraper.Mercado_Livre import scrap_mercado_livre
from export import save_results
from importer import *

# SCRAPINGGGGGG
def scraping(product, marketplaces):
    browser = get_browser()
    driver = initialize_browser(browser)
    all_data = []

    # URL Selector
    for m in marketplaces:
        if m == "Amazon_USA":
            names, prices = scrap_amazon_usa(driver, product)
        elif m == "Amazon_BR":
            names, prices = scrap_amazon_br(driver, product)
        elif m == "Mercado_Livre":
            names, prices = scrap_mercado_livre(driver, product)
        else:
            continue

        for name, price in zip(names, prices):
            all_data.append({"product": product, "marketplace": m, "name": name, "price": price})

    driver.quit()
    save_results(all_data, product)
