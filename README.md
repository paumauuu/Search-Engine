# Let's search the CIA

This is a simple search engine for the CIA website built with Python, Whoosh and Flask by Paula Makowe and Azamas Krause as part of the *AI and the Web* seminar at the University of Osnabrück.

It demonstrates the basic components of a search engine, including crawling web pages, indexing their content, processing search queries and displaying relevant results through a web interface.

## 1. Technologies & Libraries

Our project uses the following technologies and libraries:

- **Python** – Main programming language
- **Requests** – Sends HTTP requests to retrieve web pages
- **BeautifulSoup** – Parses HTML and extracts page content
- **Whoosh** – Creates and searches the index
- **Flask** – Runs the web application
- **HTML and CSS** – Structure and styling of the frontend

## 2. Project Structure

(This is how your files should be organized in the project folder for the application to run correctly :D)

```text
Search-Engine/
│
├── crawler.py
├── whoosh_indexer.py
├── app.py
├── crawled_pages.json
├── indexdir/
│
├── templates/
│   ├── index.html
│   └── results.html
│
├── static/
│   └── style.css
│
├── requirements.txt
└── README.md
```

**File descriptions (briefly):**

- `crawler.py`: Crawls the CIA website and saves the extracted pages.
- `crawled_pages.json`: Stores the crawled page URLs, titles and text content.
- `whoosh_indexer.py`: Creates the Whoosh index and includes basic search functionality.
- `indexdir/`: Contains the generated search index.
- `app.py`: Connects the search functionality to the Flask application.
- `templates/`: Contains the HTML templates for the homepage and search results.
- `static/style.css`: Contains the styling for the frontend.
- `requirements.txt`: Lists the Python dependencies.

## 3. Installation

1. Create and activate a virtual environment:

```bash
python -m venv .venv
```

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 4. Step by Step: How to Run Our Search Engine

### 1. Run the crawler

```bash
python crawler.py
```

### 2. Create the search index

```bash
python whoosh_indexer.py
```

### 3. Start the web application

```bash
python app.py
```

You should now see a link in your terminal. Use it to open the search engine in your browser of choice.

## 5. Search Functionality & Additional Features

The crawler is designed for the selected website and currently uses a limit of 500 HTML pages to keep the crawl manageable for the project demonstration.

The search engine uses Whoosh to search across page titles, content and URLs. It uses a `MultifieldParser` with an `AndGroup`, meaning all search terms must match, while title matches receive a higher relevance weight (boost factor of 3.0).

Results are ranked by relevance and displayed in groups of up to ten, including the page title, URL and a short text preview with matching search terms highlighted. **Pagination** allows users to navigate between result pages, with the current page and total number of pages displayed. Empty queries return no results.

To improve the search experience, we implemented title boosting, multi-field search, query-aware previews with highlighted terms, pagination and a great design ;).

These features make the search results more relevant, informative and easier to navigate.

Have fun searching the CIA! ;)