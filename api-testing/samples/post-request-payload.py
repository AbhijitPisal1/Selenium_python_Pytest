import requests
import json
from apiData import *
from payLoad import *
from configuration import *


addbook_url = getConfig()['API']['endpoint'] + ApiResources.addBook
header = {'Content-Type':'application/json'}

response_addBook = requests.post(addbook_url, json = addBookPayload('tester'), headers = header,)

response_json = response_addBook.json()
bookId = response_json['ID']
print(bookId)

status_code = response_addBook.status_code
assert status_code == 200


##### delete the book we created
deleteBook_url = getConfig()['API']['endpoint'] + ApiResources.deleteBook

response_deleteBook =  requests.post(deleteBook_url,json={'ID':bookId},headers=header,)

assert response_deleteBook.status_code == 200

delete_json = response_deleteBook.json()
print(delete_json)
assert delete_json['msg'] == 'book is successfully deleted'
