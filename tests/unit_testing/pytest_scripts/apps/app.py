import requests

def get_user_profile(user_id):
    """Fetch user data from an external API"""
    url = f"https://api.example.com/users/{user_id}"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return {
            "name": data["name"],
            "email": data["email"],
            "active": data["status"] == "active"
        }
    else:
        raise ConnectionError("Failed to fetch user data")
