import json
import os
from whoosh.index import create_in
from whoosh.fields import Schema, TEXT, ID
from whoosh.qparser import AndGroup, QueryParser

# Load the crawled pages from the JSON file
with open("crawled_pages.json", "r", encoding="utf-8") as file:
    pages = json.load(file)

# Define structure of the index
schema = Schema(
    url=ID(stored=True, unique=True),
    content=TEXT
)

# Create a directory for the Whoosh index (if it doesn't exist yet)
if not os.path.exists("indexdir"):
    os.mkdir("indexdir")

# Create the Whoosh index
ix = create_in("indexdir", schema)

# Add all crawled pages to the index
writer = ix.writer()

for url, content in pages.items():
    writer.add_document(url=url, content=content)

writer.commit()

# Search for pages containing all search words
def search(query_string):

    # Return empty list if search query is empty
    if not query_string.strip():
        return []

    # Convert the search query into a Whoosh query
    query = QueryParser("content", ix.schema, group=AndGroup).parse(query_string)

    # Search the index
    with ix.searcher() as searcher:
        results = searcher.search(query)

        # Return the URLs of the matching pages
        return [result["url"] for result in results]


# Test the search function
print("Search results:", search("world wide"))
print("Empty search:", search(""))
print("Non-existing word:", search("xyzabc"))
print("Number of pages indexed:", len(pages))

