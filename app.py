import re
from flask import Flask, render_template, request
from whoosh.index import open_dir
from whoosh.qparser import MultifieldParser, AndGroup, OrGroup

# Create the Flask application
app = Flask(__name__)

# Open the Whoosh index
ix = open_dir("indexdir")


def search(query_string, page_number):

    if not query_string.strip():
        return [], 0

    # Titles are more important than normal content matches
    parser = MultifieldParser(["title", "content", "url_words"], ix.schema, fieldboosts={"title": 6.9, "url_words": 2.0}, group=AndGroup)

    query = parser.parse(query_string)

    with ix.searcher() as searcher:
        results = searcher.search(query, limit=None)

        # if we dont find anything try searching for individual words instead
        if len(results) == 0:
            parser = MultifieldParser(["title", "content", "url_words"], ix.schema, group=OrGroup, fieldboosts={"title": 3.0})
            query = parser.parse(query_string)
            results = searcher.search(query, limit=None)

        # 10 results per page
        total_pages = (len(results) + 9) // 10
        start = (page_number - 1) * 10
        end = start + 10

        search_results = []

        for result in results[start:end]:

            content = result["content"]

            # Find all search words in the page content
            search_words = query_string.split()
            content_lower = content.lower()
            matches = []

            for word in search_words:
                position = content_lower.find(word.lower())

                if position != -1:
                    matches.append((position, word))

            # Create a preview around first matching word
            if matches:
                position = matches[0][0]
                start = max(0, position - 60)
                end = min(len(content), position + 109)

                teaser = content[start:end]

                if start > 0:
                    teaser = "..." + teaser

                if end < len(content):
                    teaser = teaser + "..."

                #Store matching words for highlighting
                matched_words = [word for pos, word in matches]

            else:
                teaser = content[:169]

                if len(content) > 169:
                    teaser = teaser + "..."

                matched_words = []

            # Split teaser into matching and not matching parts
            teaser_parts = []
            marked_words = []

            if matched_words:
                sorted_words = sorted(matched_words, key=len, reverse=True)
                words = [re.escape(word) for word in sorted_words]
                pattern = re.compile("|".join(words), re.IGNORECASE)

                last_end = 0

                for match in pattern.finditer(teaser):
                    word = match.group()

                    teaser_parts.append({"text": teaser[last_end:match.start()], "matched": False})

                    if word.lower() not in marked_words:
                        teaser_parts.append({"text": word, "matched": True})
                        marked_words.append(word.lower())
                    else:
                        teaser_parts.append({"text": word, "matched": False})

                    last_end = match.end()

                teaser_parts.append({"text": teaser[last_end:], "matched": False})

            else:
                teaser_parts.append({"text": teaser, "matched": False})

            # Random Information for the user
            page = {"url": result["url"], "title": result["title"], "teaser_parts": teaser_parts}

            search_results.append(page)

        return search_results, total_pages


# Display the homepage (defined in index.html)
@app.route("/")
def home():
    return render_template("index.html")


# Process the search query
@app.route("/search")
def search_page():

    query = request.args.get("q", "")

    #default is page 1
    page_number = max(1, request.args.get("page", 1, type=int))

    results, total_pages = search(query, page_number)

    # Create a range of page numbers for pagination (add on, allowing the user to navigate through results)
    pages = range(1, total_pages + 1)

    return render_template("results.html", results=results, query=query, page_number=page_number, total_pages=total_pages)


# Run the application
if __name__ == "__main__":
    app.run(debug=True, port=5001)
