
from importer import *

def scrap_amazon_usa(driver, search):
    Product_names = []
    Product_prices = []

    # Loop for 5 pages and URL maker
    for page in range(1, 6):
        url = f"https://www.amazon.com/s?k={urllib.parse.quote(search)}&page={page}"
        driver.get(url)
        time.sleep(2)
        print(f"Scraping: {url}")

        # Scraping Names
        names = driver.find_elements(
            By.CSS_SELECTOR,
            "h2.a-size-base-plus.a-spacing-none.a-color-base.a-text-normal, "
            "h2.a-size-medium.a-spacing-none.a-color-base.a-text-normal"
        )
        
        # Scraping prices
        wholeprices = driver.find_elements(By.CLASS_NAME, "a-price-whole")
        fractionprices = driver.find_elements(By.CLASS_NAME, "a-price-fraction")

        Product_names.extend([el.text for el in names])

        # Great price filtering
        for i in range(len(names)):
            if i < len(wholeprices) and i < len(fractionprices):
                whole = wholeprices[i].text.strip()
                fraction = fractionprices[i].text.strip()
                price = whole + "." + fraction if whole and fraction else "N/A"
            else:
                price = "N/A"
            Product_prices.append(price)

    # Returns stuff
    return Product_names, Product_prices
