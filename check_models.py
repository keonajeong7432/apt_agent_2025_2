import os
import urllib.request
import json
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
res = urllib.request.urlopen(url)
data = json.loads(res.read())

for m in data["models"]:
    if "gemini" in m["name"]:
        print(m["name"].replace("models/", ""))