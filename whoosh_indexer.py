import json
from whoosh.index import create_in
from whoosh.fields import Schema, TEXT, ID

# Load the crawled pages from the JSON file
with open("crawled_pages.json", "r", encoding="utf-8") as file:
    pages = json.load(file)