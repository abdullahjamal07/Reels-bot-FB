import os
import requests

page_id = os.environ.get("FB_PAGE_ID")
token = os.environ.get("FB_PAGE_TOKEN")

if not page_id or not token:
    raise ValueError("FB_PAGE_ID ya FB_PAGE_TOKEN missing hai!")

url = f"https://graph.facebook.com/v21.0/{page_id}"
params = {
    "fields": "id,name",
    "access_token": token,
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()
data = response.json()

print("Connected to Facebook Page:", data.get("name"), "| ID:", data.get("id"))
