import responses, requests


@responses.activate
def test_mock_api():
    responses.add(responses.GET, "https://api.example.com/user/1",
                  json={"id": 1, "name": "John"}, status=200)

    resp = requests.get("https://api.example.com/user/1")
    assert resp.json()["name"] == "John"
