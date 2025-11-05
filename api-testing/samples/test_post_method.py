import pytest
import requests
from apiData import *
from payLoad import *
from configuration import *


@pytest.fixture(scope="module")
def base_setup():
    """Fixture to set up base URL and headers."""
    base_url = getConfig()['API']['endpoint']
    headers = {'Content-Type': 'application/json'}
    return base_url, headers


def test_add_and_delete_book(base_setup):
    """Test adding and deleting a book in the Library API"""
    base_url, headers = base_setup

    # Step 1: Add a book
    addbook_url = base_url + ApiResources.addBook
    response_addBook = requests.post(
        addbook_url,
        json=addBookPayload('tester'),
        headers=headers
    )

    # Validate status code
    assert response_addBook.status_code == 200, f"Add book failed: {response_addBook.text}"

    # Extract book ID
    response_json = response_addBook.json()
    assert 'ID' in response_json, f"ID not found in response: {response_json}"
    book_id = response_json['ID']
    print(f"\n Book added with ID: {book_id}")

    # Step 2: Delete the same book
    deleteBook_url = base_url + ApiResources.deleteBook
    response_deleteBook = requests.post(
        deleteBook_url,
        json={'ID': book_id},
        headers=headers
    )

    # Validate delete status
    assert response_deleteBook.status_code == 200, f"Delete failed: {response_deleteBook.text}"

    delete_json = response_deleteBook.json()
    print(f"\n Delete response: {delete_json}")

    # Validate message
    assert delete_json.get('msg') == 'book is successfully deleted', \
        f"Unexpected delete message: {delete_json}"
