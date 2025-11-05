import requests
from configuration import *


# ******** Sending Cookies ******** #
# Sending cookies along with a GET request
cookie = {'visit-month': 'February'}
response_req = requests.get(
    "https://rahulshettyacademy.com",
    cookies=cookie,
    timeout=3
)
print(response_req.status_code)

# ******** Using Sessions ******** #
# Sessions allow you to persist cookies across multiple requests
se = requests.session()
se.cookies.update({'visit-month': 'February'})  # Add a cookie to the session

# Example request using session (cookie persists)
res1 = se.get(
    'https://httpbin.org/cookies',
    cookies={'visit-year': '2023'}  # Additional cookie for this request
)
print(f"res1 text is: {res1.text}")

# Example request without session (cookie not persisted across requests)
res2 = requests.get(
    'https://httpbin.org/cookies',
    cookies={'visit-year': '2023'}
)
print(f"res2 text is: {res2.text}")

# ******** Disabling Redirects ******** #
# By default, requests follow redirects automatically.
# Use allow_redirects=False to prevent automatic redirect handling
redirect_false_req = requests.get(
    "https://rahulshettyacademy.com",
    allow_redirects=False
)
print(redirect_false_req.status_code)

# ******** Uploading Files ******** #
# Upload a file using multipart/form-data
file_url = 'https://petstore.swagger.io/v2/pet/9843217/uploadImage'
image = {'file': open('picture.jpg', 'rb')}  # Open file in binary mode
upload_req = requests.post(file_url, files=image)
print(upload_req.status_code)
print(upload_req.text)
