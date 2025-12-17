import os
import requests
 
CONFLUENCE_URL = os.getenv("CONFLUENCE_URL")
CONFLUENCE_TOKEN = os.getenv("CONFLUENCE_TOKEN")
SPACE_KEY = os.getenv("CONFLUENCE_SPACE_KEY")
 
HEADERS = {
    "Authorization": f"Bearer {CONFLUENCE_TOKEN}",
    "Accept": "application/json",
}
 
def fetch_confluence_pages(limit: int = 50):
    """
    Fetch pages from a Confluence space
    """
    if not CONFLUENCE_URL or not CONFLUENCE_TOKEN or not SPACE_KEY:
        raise ValueError("Confluence environment variables are missing")
 
    url = f"{CONFLUENCE_URL}/wiki/rest/api/content"
    params = {
        "spaceKey": SPACE_KEY,
        "limit": limit,
        "expand": "body.storage"
    }
 
    response = requests.get(url, headers=HEADERS, params=params)
    response.raise_for_status()
 
    pages = []
    for page in response.json().get("results", []):
        pages.append({
            "title": page["title"],
            "content": page["body"]["storage"]["value"]
        })
 
    return pages