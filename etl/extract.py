import requests
from bs4 import BeautifulSoup
import re 
import pandas as pd 
import os

def extract_book(url):
    response = requests.get(url)

    soup = BeautifulSoup(response.content, 'html.parser')

    books = []
    for book in soup.select('.product_pod'):
        title = book.h3.a['title'].strip()
        price = book.select_one('.price_color').text
        availability = book.select_one('.availability').text
        books.append({
            'title': title,
            'price': price,
            'availability': availability
                    })

    # Convert to DataFrame
    df = pd.DataFrame(books)
    return df


