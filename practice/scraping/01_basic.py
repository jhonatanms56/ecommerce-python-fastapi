import requests
import re

url = "https://www.apple.com/shop/buy-mac/macbook-air"
response = requests.get(url)
if response.status_code == 200:
    print(response.text)
else:
    print(f"There was an error {requests.status_codes}")

price_patter = r''