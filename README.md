# Let's search the CIA

A simple search engine built with Python, Whoosh and Flask by Paula Makowe and Azamas Krause as part of the *AI and the Web* seminar at the University of Osnabrück.

The project demonstrates the basic components of a search engine including crawling web pages, indexing their content, processing search queries and displaying relevant results through a web interface.

## 1. Project Overview

Our search engine crawls pages from the [CIA website](https://www.cia.gov/), extracts their content and makes it searchable.

It consists of four main components:

- **Crawler:** Visits pages on the selected website and extracts their text content.
- **Indexer:** Uses Whoosh to create a searchable index of the crawled pages.
- **Search functionality:** Processes user queries and finds matching pages.
- **Frontend:** Provides a simple web interface where users can enter search queries and view the results.

## 2. Technologies

The project uses the following technologies and libraries:

- **Python** – Main programming language
- **Requests** – Sends HTTP requests to retrieve web pages
- **BeautifulSoup** – Parses HTML and extracts page content
- **Whoosh** – Creates and searches the index
- **Flask** – Runs the web application
- **HTML and CSS** – Structure and styling of the frontend

## 3. Project Structure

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

**File descriptions:**

- `crawler.py`: Crawls the selected website and saves the extracted pages.
- `crawled_pages.json`: Stores the crawled page URLs, titles and text content.
- `whoosh_indexer.py`: Creates the Whoosh index and includes basic search functionality.
- `indexdir/`: Contains the generated search index.
- `app.py`: Connects the search functionality to the Flask application.
- `templates/`: Contains the HTML templates for the homepage and search results.
- `static/style.css`: Contains the styling for the frontend.
- `requirements.txt`: Lists the Python dependencies.

## 4. Installation

1. Create and activate a virtual environment:

```bash
python -m venv .venv
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 5. How to Run the Search Engine

The components need to be executed in the following order.

### 1. Run the crawler

```bash
python crawler.py
```

The crawler starts at `https://www.cia.gov/` and follows links within the same website.

It extracts the page title and text content from HTML pages. Script, style and noscript elements are removed before the text is extracted.

The crawler currently stores up to 500 HTML pages in `crawled_pages.json`.

### 2. Create the search index

```bash
python whoosh_indexer.py
```

The indexer reads the data from `crawled_pages.json` and creates a Whoosh index.

Each indexed page contains:

- Its URL
- Its title
- Its text content
- The words from its URL, which are also searchable

The index is stored in the `indexdir/` folder.

### 3. Start the web application

```bash
python app.py
```

Once Flask is running, open the following address in your browser:

`http://127.0.0.1:5000`

You can now enter a search query and view the matching pages.

**Note:** Whenever the crawler is run again, the index should also be rebuilt before starting the web application.

## 6. Search Functionality

The search engine uses Whoosh to process queries and retrieve matching pages.

It searches across three fields:

- **Title**
- **Content**
- **URL**

The query parser uses `MultifieldParser` with an `AndGroup`. This means that all search terms must match for a page to be returned.

Additionally, title matches receive a higher weight (boost factor of 3.0) than matches in the other fields. This helps prioritise pages whose titles are particularly relevant to the search query.

The results are ranked by their relevance score. The frontend displays up to ten results, including the page title, URL and a short text preview around a matching search term. The matching term is highlighted in the preview.

Empty queries return no results.

## 7. Additional Features

Besides the basic search functionality, we implemented three improvements:

- **Title boosting:** Matches in page titles receive a higher relevance weight, helping users find more relevant pages.
- **Multi-field search:** The search engine looks for terms in page titles, page content and URLs instead of searching only one field.
- **Query-aware previews:** Search results display a short text excerpt around a matching search term, which is visually highlighted.

These features make the search results more useful and relevant.

## 8. Notes

The crawler is designed for the selected website and currently uses a limit of 500 HTML pages to keep the crawl manageable for the project demonstration.

The search index is generated locally and needs to be rebuilt after new pages have been crawled.

To use the search engine, all steps above should be completed in the specified order.

Have fun searching the CIA! ;)
