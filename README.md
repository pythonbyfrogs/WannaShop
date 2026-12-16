# Do you WannaShop?

**WannaShop** is a simple and user-friendly product monitor and web scraper built with Selenium. It collects product names and prices from selected items across different marketplaces and organizes the results into spreadsheets.

Users can choose between exporting their data as `.csv` or `.xlsx` (Excel) files, making it easier to track products, compare prices, and find the best deals.

## About

What's WannaShop? It's a lightweight and simple product monitor and web scraper. All collected data is stored in DataFrames folder.

Have you ever tried to find the perfect deal or the best price for a product? WannaShop saves you time and effort by doing the searching for you.

Just open your terminal, type `wannashop`, choose a command, and start exploring your tracked products or searching for new ones.

## Features

### Beta Notice

WannaShop is currently in beta. Some features and folder paths may change in future updates. Folder paths will be revised in upcoming releases.

### Product Tracker & Monitor

Keep an eye on the products you want without constantly searching for them.

WannaShop lets you add products to your tracking list, check their prices, monitor price changes, and remove them whenever you want — all through simple terminal commands.

### Price History

Never lose track of a price again.

WannaShop stores collected price data, allowing you to look back at previous results and follow how product prices change over time.

### Spreadsheet Export

Want to take your data somewhere else?

Export collected information into .csv or .xlsx files and organize, analyze, or compare your results using your favorite spreadsheet software.

## Supported Marketplaces

### Marketplaces

Amazon (USA)

Amazon (Brazil)

Mercado Livre (Brazil)

More marketplaces will be added soon!

### WebSites
 - https://www.amazon.com/
 - https://www.amazon.com.br/
 - https://www.mercadolivre.com.br/

### Disclaimer

WannaShop does not guarantee the availability or accuracy of marketplace listings and advertisements. It only collects the available product information and stores it for monitoring and spreadsheet export.

## ⚙️ Installation

### Prerequisites

- Python 3.10+
- Git
- pip

### Installation Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/pythonbyfrogs/WannaShop.git
   cd WannaShop
   ```

2. Run the installer:

   **Windows (PowerShell):**

   ```powershell
   .\installer\install.ps1
   ```

   **Linux:**

   ```bash
   bash installer/install.sh
   ```

3. Once the installation is complete, open a new terminal and run:

   ```bash
   wannashop
   ```

## Usage

Usage will be added next commit

## Commands

![Example of the generated spreadsheet](assets/preview_main.png)

### Available Commands:

 - `wannashop` (No command)
 - `wannashop tracked "product"`
 - `wannashop untrack "product"`
 - `wannashop monitor`
 - `wannashop browser` (Flag `-s` or `--switch` ables to switch browser)
 - `wannashop shop`
 - `wannashop scrap "product"`

### How do they work?

`wannashop`

Show all tracked products

`wannashop tracked "product"`

Search for "product" in tracked products database and show "product's" infos, also, save log in historic

`wannashop untrack "product"`

Search for "product" in tracked products database and delete "product's" infos, also, save log in historic

`wannashop monitor`

Show all tracked products and browser (New features for monitor will be added soon)

`wannashop browser`

Show user's browser, if command have flags `-s` or `--switch` ables user to switch the browser

`wannashop shop`

Ables user to track a new product, the flow is:
 - select product
 - select marketplaces
 - configure stuff (Actually it's a beta ver. don't have nothing to config, will be added soon)
 - product tracked!

`wannashop scrap "product"`

Scraps the product in argument and saves data in Dataframes/


### Drink more water. 🥤
![Example of the generated spreadsheet](assets/preview_cli.png)