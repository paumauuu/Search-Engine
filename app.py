from flask import Flask, render_template, request 
from whoosh.index import open_dir
from whoosh.qparser import MultifieldParser, AndGroup

# Create the Flask application
app = Flask(__name__)

# Open the Whoosh index
ix = open_dir("indexdir")

def search(query_string):

    if not query_string.strip():
        return []

    #titles are more important than normal content matches
    parser = MultifieldParser(["title", "content", "url_words"],ix.schema,fieldboosts={"title": 3.0},group=AndGroup)

    query = parser.parse(query_string)

    with ix.searcher() as searcher:
        results = searcher.search(query)

        search_results = []

        for result in results:

            #take first 169 characters as  preview of page
            teaser = result["content"][:169]

            if len(result["content"]) > 169:
                teaser = teaser + "..."

            #information for user
            page = {"url": result["url"],"title": result["title"],"teaser": teaser}

            search_results.append(page)

        return search_results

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