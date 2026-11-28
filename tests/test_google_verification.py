import pytest

def test_google_search_console_verification_route(client):
    """Verifies that the Google verification HTML file is served at root URL with 200 OK and text/html."""
    response = client.get('/google0ef7eca96087771c.html')
    assert response.status_code == 200
    assert 'text/html' in response.content_type
    assert response.data == b'google-site-verification: google0ef7eca96087771c.html'
    assert b'404' not in response.data
