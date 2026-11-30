
import json

# Load the crawled pages from the JSON file
with open("crawled_pages.json", "r", encoding="utf-8") as file:
    pages = json.load(file)

print("Number of pages:", len(pages))

# Create an empty dictionary for the inverted index
index = {}

# Go through every page and its text content
for url, content in pages.items():

    # Split the text into individual words and convert them to lowercase
    words = content.lower().split()

    # Add each word to the index with its corresponding URL
    for word in words:
        if word not in index:
            index[word] = []

        if url not in index[word]:
            index[word].append(url)

print("Number of unique words:", len(index))


# Search for pages that contain all given words
def search(words):
    # Return an empty list if no search words were given
    if not words:
        return []
    
    # Convert search words to lowercase
    words = [word.lower() for word in words]

    # Find the URLs containing the first word
    results = set(index.get(words[0], []))

    # Keep only URLs that also contain every other word
    for word in words[1:]:
        results = results.intersection(index.get(word, []))

    return list(results)


# Test the search function
print("One word:", search(["world"]))
print("Two words:", search(["world", "wide"]))
print("Non-existing word:", search(["xyzabc"]))
print("Empty search:", search([]))
