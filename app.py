from flask import Flask, render_template, request 
from whoosh.index import open_dir
from whoosh.qparser import QueryParser, AndGroup

# Create the Flask application
app = Flask(__name__)

# Open the Whoosh index
ix = open_dir("indexdir")

# Search for pages containing all search words (our whoosh search function)
def search(query_string):

    if not query_string.strip():
        return []

    query = QueryParser("content", ix.schema, group=AndGroup).parse(query_string)

    with ix.searcher() as searcher:
        results = searcher.search(query)

        return [result["url"] for result in results]

# Display the homepage (defined in index.html)
@app.route("/")
def home():
    return render_template("index.html")

# Process the search query
@app.route("/search")
def search_page():

    # Get the search query from the URL
    query = request.args.get("q", "")

    # Search for matching pages using Whoosh
    results = search(query)

    return render_template("results.html", results=results, query=query)

# Run the application
if __name__ == "__main__":
    app.run(debug=True)