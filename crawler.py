import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urldefrag, urljoin, urlparse

# Set the starting URL and identify the server we want to crawl
link = "https://www.cia.gov/"
server = urlparse(link).netloc

# List of URLs waiting to be visited and URLs already visited
agenda = []
agenda.append(link)
visited = set()
pages = {}

# Crawl until 500 HTML pages have been indexed or no more URLs are available
# This limit avoids overloading the server and keeps the crawl manageable
while agenda and len(pages) < 500:
    url = agenda.pop()

    if url not in visited:
        visited.add(url)

        # Send a request to the current URL
        try:
            req = requests.get(url,headers={"User-Agent": "AIWebPageCheck/1.0"},timeout=15,allow_redirects=False)

        except requests.RequestException as error:
            req = None
            print(error)

        if req is not None:
            print("Get", req.status_code, req.url)

            # Check if the server redirects the request to another URL
            if req.is_redirect:
                target = urljoin(url, req.headers["Location"])
                target = urldefrag(target).url

                if urlparse(target).netloc == server and urlparse(target).scheme in ["http", "https"] and not urlparse(target).query:
                    if target not in visited and target not in agenda:
                        agenda.append(target)

            # Only process pages that were successfully retrieved and contain HTML
            if req.status_code == 200:
                content_type = req.headers.get("Content-Type", "")

                if "text/html" in content_type.lower():
                    soup = BeautifulSoup(req.content, "html.parser")

                    for element in soup(["script", "style", "noscript"]):
                        element.decompose()

                    # Extract the title and content of the page
                    if soup.title is not None:
                        title = soup.title.get_text(strip=True)
                    else:
                        title = req.url

                    content = soup.get_text(" ", strip=True)

                    #now we save both the title and the actual text of the page
                    pages[req.url] = {"title": title,"content": content}

                    # Find all links on the current page and add them to the agenda (if they belong to the same server)
                    for link in soup.select("a[href]"):
                        target = urljoin(req.url, link["href"])
                        target = urldefrag(target).url

                        # Only follow links that belong to the same server
                        if urlparse(target).netloc == server and urlparse(target).scheme in ["http", "https"] and not urlparse(target).query:

                            # Skip URLs that have already been visited or are waiting in the agenda
                            if target not in visited and target not in agenda:
                                print("Found", target)
                                agenda.append(target)

# Print the final crawling results
print("i'm finished")
print("visited count:", len(visited))
print("unique visited count:", len(set(visited)))

# Save all crawled pages so the indexer can access them
with open("crawled_pages.json", "w", encoding="utf-8") as file:
    json.dump(pages, file, ensure_ascii=False, indent=2)