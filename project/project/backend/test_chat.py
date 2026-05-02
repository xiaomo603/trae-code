import urllib.request
import urllib.error
import json

url = "http://localhost:8000/chat"
headers = {"Content-Type": "application/json"}
data = {"message": "Hello"}
data_json = json.dumps(data).encode('utf-8')

try:
    req = urllib.request.Request(url, data=data_json, headers=headers, method='POST')
    with urllib.request.urlopen(req) as response:
        status_code = response.getcode()
        response_text = response.read().decode('utf-8')
        print(f"Status code: {status_code}")
        print(f"Response: {response_text}")
except urllib.error.HTTPError as e:
    print(f"HTTP Error: {e.code} - {e.read().decode('utf-8')}")
except Exception as e:
    print(f"Error: {e}")
