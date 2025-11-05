import json
import requests

BASE_URL = "http://216.10.245.166/Library/GetBook.php"


def test_get_books_by_author():
    """Test GET request with query parameter 'AuthorName'"""

    # Step 1: Send GET request
    response = requests.get(BASE_URL, params={'AuthorName': 'Abhijit Pisal'})

    # Step 2: Validate Status Code
    assert response.status_code == 200, f"Unexpected status code: {response.status_code}"

    # Step 3: Validate Headers
    assert "application/json" in response.headers["Content-Type"]

    # Step 4: Validate Response Time (Performance)
    assert response.elapsed.total_seconds() < 2, f"API too slow: {response.elapsed.total_seconds()} sec"

    # Step 5: Parse Response JSON
    json_response = response.json()
    assert isinstance(json_response, list), "Response is not a list"

    # Step 6: Verify Expected Book Present
    expected_book = {
        'book_name': 'Learn Automation with Java by Abhijit',
        'isbn': 'Vin',
        'aisle': '2909'
    }

    # Search for the expected book
    actual_book = next((book for book in json_response if book['isbn'] == 'Vin'), None)
    assert actual_book is not None, "Book with ISBN 'Vin' not found"
    assert actual_book == expected_book, f"Book details mismatch: {actual_book}"

    # Step 7: Optional logging
    print(f"\nURL Used: {response.url}")
    print(f"\nResponse Time: {response.elapsed.total_seconds()}s")
