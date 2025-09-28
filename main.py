from etl.extract import extract_book
from etl.transform import transform_data
from etl.load import load_data
import os


def main():


    url = "https://books.toscrape.com/"

    df_books = extract_book(url)
    df_cleaned = transform_data(df_books)

    load_data(df_cleaned)

if __name__ == "__main__":
    main()