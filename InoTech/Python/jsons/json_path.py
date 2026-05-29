# First install: pip install jsonpath-ng
from jsonpath_ng import parse

json_data = {
    "store": {
        "book": [
            {"title": "Book 1", "price": 10},
            {"title": "Book 2", "price": 15},
            {"title": "Book 3", "price": 20}
        ]
    }
}

# Find all book titles
jsonpath_expr = parse("$.store.book[*].title")
matches = [match.value for match in jsonpath_expr.find(json_data)]
print(matches) 

# Filter using Python
books = json_data["store"]["book"]

expensive_books = [book for book in books if book["price"] > 12]
print(expensive_books)
