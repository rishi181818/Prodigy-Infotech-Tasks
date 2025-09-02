import requests
from bs4 import BeautifulSoup
import pandas as pd


url = "http://books.toscrape.com/catalogue/page-{}.html"

product_names = []
product_prices = []
product_ratings = []


for page in range(1, 6):
    response = requests.get(url.format(page))
    soup = BeautifulSoup(response.text, "html.parser")

    
    products = soup.find_all("article", class_="product_pod")

    for product in products:
       
        name = product.h3.a["title"]
        product_names.append(name)

        
        price = product.find("p", class_="price_color").text
        product_prices.append(price)

        
        rating = product.p["class"][1]  
        product_ratings.append(rating)


data = pd.DataFrame({
    "Name": product_names,
    "Price": product_prices,
    "Rating": product_ratings
})

data.to_csv("products.csv", index=False, encoding="utf-8")

print("✅ Scraping completed! Data saved in products.csv")
