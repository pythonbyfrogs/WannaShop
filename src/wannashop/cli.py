
import argparse
from functions import switch_browser
from wannashop.main import (
    wannashop,
    tracked,
    untrack,
    monitor,
    browser,
    shop,
    scrap
)

# Program setup
parser = argparse.ArgumentParser(description="WannaShop - Product Monitor")
subparsers = parser.add_subparsers(dest="command")

# Tracked
tracked_parser = subparsers.add_parser("tracked")
tracked_parser.add_argument("product")

# Untrack
untrack_parser = subparsers.add_parser("untrack")
untrack_parser.add_argument("product")

# Monitor
subparsers.add_parser("monitor")

# Browser
browser_parser = subparsers.add_parser(
    "browser",
    help="Browser settings"
)

browser_parser.add_argument(
    "-s",
    "--switch",
    action="store_true",
    help="Switch the default browser"
)

# Shop
subparsers.add_parser("shop")

# Scrap
scrap_parser = subparsers.add_parser("scrap")
scrap_parser.add_argument("product")
scrap_parser.add_argument("marketplace")

# Add stuff to parser
args = parser.parse_args()

# Execute
if args.command is None:
    wannashop()
elif args.command == "tracked":
    tracked(args.product)
elif args.command == "untrack":
    untrack(args.product)
elif args.command == "monitor":
    monitor()
elif args.command == "browser":
    if args.switch:
        switch_browser()
    else:
        browser()
elif args.command == "shop":
    shop()
elif args.command == "scrap":
    scrap(args.product, args.marketplace)
