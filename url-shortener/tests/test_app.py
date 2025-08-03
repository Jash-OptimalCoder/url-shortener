from app.main import app
import json

def test_home():
    client = app.test_client()
    res = client.post('/api/shorten', json={"url": "https://example.com"})
    assert res.status_code == 201
 
