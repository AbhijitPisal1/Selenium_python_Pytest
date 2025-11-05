# auth_methods_demo.py
"""
This file demonstrates different ways to pass authentication using Python's requests library.
For better security, you should store credentials (username, password, tokens, API keys)
in a separate configuration file (e.g., configuration.py) or environment variables.
"""

import requests

# ******** 1. Basic Authentication ******** #
# Using username and password directly (or from configuration file)
url_basic = "https://api.github.com/user"
response_basic = requests.get(
    url_basic,
    verify=False,  # Disable SSL verification (only for testing, not recommended in production)
    auth=('testUser1', 'test123')  # or (GITHUB_USERNAME, GITHUB_PASSWORD)
)
print("Basic Auth Status:", response_basic.status_code)

# ******** 2. API Key Authentication ******** #
# API keys can be passed via headers or query parameters
url_api_key = "https://api.example.com/data"

# Passing API key in headers
headers_api = {
    "x-api-key": "your_api_key"  # or API_KEY from config
}
response_api_header = requests.get(url_api_key, headers=headers_api)
print("API Key (header) Status:", response_api_header.status_code)

# Passing API key as query parameter
params_api = {"api_key": "your_api_key"}  # or API_KEY from config
response_api_param = requests.get(url_api_key, params=params_api)
print("API Key (param) Status:", response_api_param.status_code)

# ******** 3. Bearer Token / OAuth2 Authentication ******** #
url_bearer = "https://api.example.com/protected"
headers_bearer = {
    "Authorization": "Bearer your_bearer_token"  # or BEARER_TOKEN from config
}
response_bearer = requests.get(url_bearer, headers=headers_bearer)
print("Bearer Token Status:", response_bearer.status_code)

# ******** 4. Session with Authentication ******** #
# Useful to persist cookies or headers across multiple requests
session = requests.Session()
session.auth = ('testUser1', 'test123')  # Basic Auth for all session requests

# Example request using session
response_session = session.get(url_basic)
print("Session Auth Status:", response_session.status_code)

# ******** Notes ******** #
# 1. Storing credentials in code is insecure. Prefer:
#    - environment variables
#    - configuration file (import as shown)
#    - secret managers for production
# 2. Always use HTTPS to protect credentials in transit

# ******** Authentication Methods Overview ******** #
"""
1. Basic Authentication:
   - What: Sends username and password with each request (encoded in base64).
   - How: Use requests.get(url, auth=(username, password)).
   - When: Simple APIs or testing, mainly for internal/private APIs.
   - Why: Easy to implement, but not very secure over plain HTTP. Always use HTTPS.

2. API Key Authentication:
   - What: Uses a unique key provided by the API to identify and authorize the client.
   - How: Pass the key via headers or query parameters.
   - When: Public APIs, third-party services.
   - Why: Simple and fast; no username/password required.

3. Bearer Token / OAuth2:
   - What: Token-based authentication. Token proves your identity without sending password.
   - How: Pass token in headers: Authorization: Bearer <token>
   - When: Modern APIs, OAuth2-based services (like GitHub, Google APIs).
   - Why: More secure than basic auth; tokens can expire and be revoked.

4. Session Authentication:
   - What: Maintains cookies or headers across multiple requests using a session object.
   - How: Use requests.Session() and update cookies/headers.
   - When: When interacting with web applications that rely on cookies (login sessions).
   - Why: Reduces repeated authentication and preserves state.
"""