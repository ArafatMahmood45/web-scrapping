import requests
from bs4 import BeautifulSoup
import csv

base_url = "https://scrapeme.live/shop/page/{}/"

csv_file = open ("Products_inventory.csv", "w", encoding="utf-8", newline="")
writer = csv.writer(csv_file)
writer.writerow(["Image", "Price(Euro)", "Tile", "Stock", "Description"])



for page in range (1, 40):
     url = base_url.format(page)
     source = requests.get(url,timeout=10)
     soup = BeautifulSoup(source.text, "lxml")
     items = soup.find("div", class_="content-area")
     products = soup.find_all('li', class_="product")
     for product in products:
         #image
         item_image = product.find("img")
         image = item_image.get("src").split("/") if item_image else None
         image = image[7] if image else None

         #price
         price = product.find("span", class_="woocommerce-Price-amount amount").text
         price = price.replace("£", "") if price else None

         #title
         item_title = product.find("h2", class_="woocommerce-loop-product__title")
         item_title = item_title.text if item_title else None

         #product page
         link_tag = product.find("a")
         link = link_tag.get("href") if link_tag else None

         stock = None
         description = None

         if link:
             desc = requests.get(link)
             soup2 = BeautifulSoup(desc.text, "lxml")

             item_page = soup2.find("div", class_="summary entry-summary")

             #Stock
             stock = item_page.find("p", class_="stock in-stock")
             stock = stock.text if stock else None

             #Description
             description_tag = soup2.find("div", class_="woocommerce-product-details__short-description")
             description = description_tag.text.strip() if description_tag else None

         writer.writerow([image, price, item_title, stock, description])

csv_file.close()

















