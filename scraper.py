import requests
from bs4 import BeautifulSoup
import csv

# Адрес сайта, с которого собираем данные
URL = "http://books.toscrape.com/"

def get_books():
    response = requests.get(URL)
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    all_books = []

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()

        all_books.append({
            "title": title,
            "price": price,
            "availability": availability
        })

    return all_books

def save_to_csv(books, filename="books.csv"):
    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=["title", "price", "availability"])
        writer.writeheader()
        writer.writerows(books)

    print(f"Готово! Сохранено {len(books)} книг в файл {filename}")

if __name__ == "__main__":
    books = get_books()
    save_to_csv(books)