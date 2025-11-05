import json
import requests

# Send a GET request to the API with query parameters
response = requests.get(
    'http://216.10.245.166/Library/GetBook.php',
    params={'AuthorName': 'Abhijit Pisal'},
)
"""
should get :[{"book_name":"Learn Automation with Java by Abhijit","isbn":"Vin","aisle":"2909"},{"book_name":"Learn Automation with Java by me","isbn":"APP","aisle":"1812"}]

"""
# ******** Traditional way: parse JSON manually ******** #
print(response.text)                  # The raw response body as a string i.e raw text
print(type(response.text))            # <class 'str'> — response is initially a string

# Convert JSON string to Python object (list/dict) using json.loads()
dict_response = json.loads(response.text)
print(type(dict_response))            # <class 'list'> — now a Python object

# Access specific values from the parsed JSON
print(dict_response[0]['isbn'])       # Example: get ISBN of the first book


# ******** Using requests library built-in JSON parsing ******** #
# The requests library provides a convenient method .json() to parse the response directly
json_response = response.json()
print(type(json_response))            # <class 'list'> — directly returns Python object
print(json_response[0]['isbn'])       # Access ISBN in the same way as above

status_code = response.status_code
assert status_code == 200

response_header = response.headers
print(response_header)
assert 'application/json' in response_header['Content-Type']

assert response.elapsed.total_seconds() < 2

#retrieve book details using isbn value
for actualBook in json_response:
    # print(book)
    if actualBook['isbn'] == 'Vin':
        print(actualBook)
        break

expected_book = {
        'book_name': 'Learn Automation with Java by Abhijit',
        'isbn': 'Vin',
        'aisle': '2909'
    }
assert actualBook == expected_book


print(response.url) 

# Shows the final URL (after redirects, if any).
# Used for: Redirect testing or ensuring correct query parameters were used.


print(response.history)
# Shows redirect history (if the request was redirected).
# Used for: Redirect validation (like checking 301/302 behavior).

if not response.ok:
    print("Request failed")
    #Boolean shortcut for status codes < 400.

# Contains info about the original request (headers, body, method, etc.).
# Used for: Debugging — seeing exactly what was sent
print(response.request.headers)
print(response.request.method)