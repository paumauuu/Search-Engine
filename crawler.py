import requests
from bs4 import BeautifulSoup
from urllib.parse import urldefrag, urljoin, urlparse

#just setting up like variables and lists and stuff  
link = "http://info.cern.ch/hypertext/WWW/TheProject.html"
server = urlparse(link).netloc

agenda = []
agenda.append(link)
visited = []

while agenda:
    url = agenda.pop()

    if url not in visited:
        visited.append(url)

        #get t-t-t-t--t-tthe page
        try:
            req = requests.get(url,headers={"User-Agent": "AIWebPageCheck/1.0"},timeout=15,allow_redirects=False)

        except requests.RequestException as error:
            req = None
            print(error)

        if req is not None:
            print("Get", req.status_code, req.url)

            #sometimes the page sends us to a different url
            if req.is_redirect:
                target = urljoin(url, req.headers["Location"])
                target = urldefrag(target).url

                if urlparse(target).netloc == server and urlparse(target).scheme in ["http", "https"]:
                    if target not in visited and target not in agenda:
                        agenda.append(target)

            #check if the page works and is actually html
            if req.status_code == 200:
                content_type = req.headers.get("Content-Type", "")

                if "text/html" in content_type.lower():
                    soup = BeautifulSoup(req.content, "html.parser")

                    #go through all the links on the page
                    for link in soup.select("a[href]"):
                        target = urljoin(req.url, link["href"])
                        target = urldefrag(target).url

                        #make sure we stay on the same server
                        if urlparse(target).netloc == server and urlparse(target).scheme in ["http", "https"]:

                            #dont add pages we already have
                            if target not in visited and target not in agenda:
                                print("Found", target)
                                agenda.append(target)

#random ass prints just to check smth
print("i'm finished")
print("visited count:", len(visited))
print("unique visited count:", len(set(visited)))
