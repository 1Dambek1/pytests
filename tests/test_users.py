def test_get_users(client):
 data = client.get('/')
 print(data.status_code)

 assert 2== 2
 assert data.json()["data"] =="Hello"
